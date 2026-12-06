"""Uniform positive shift parameter in each indefinite class of the factorial atlas."""
import csv
from collections import Counter, defaultdict
from math import factorial, isqrt, log, sqrt
from pathlib import Path
from argparse import ArgumentParser

ROOT = Path(__file__).resolve().parent
SIZES = (1000, 10**6, 10**12)


def read_csv(name):
    with (ROOT / name).open() as stream:
        return list(csv.DictReader(stream))


def export(name, rows, write):
    path = ROOT / name
    rows = [list(map(str, row)) for row in rows]
    if write:
        with path.open("w", newline="") as stream:
            csv.writer(stream).writerows(rows)
    with path.open(newline="") as stream:
        assert list(csv.reader(stream)) == rows, name


def orbit_values(d, unit, seeds, bound):
    u, v = unit
    hits = defaultdict(set)
    for f, x, t in seeds:
        while t <= bound:
            assert x*x-d*t*t == f
            if t:
                assert f not in hits[t], (f, x, t)
                hits[t].add(f)
            x, t = u*x+d*v*t, v*x+u*t
    return dict(hits)


def divisor_overlaps_two(factorials):
    # Independent enumeration: G-F=(y-x)(y+x).
    hits = defaultdict(set)
    for g in factorials:
        for f in factorials:
            if f >= g:
                continue
            delta = g-f
            for a in range(1, isqrt(delta)+1):
                if delta % a:
                    continue
                b = delta//a
                if (b-a) % 2:
                    continue
                x = (b-a)//2
                z = x*x-f
                if z <= 0 or z % 2:
                    continue
                t = isqrt(z//2)
                if 2*t*t == z:
                    hits[t].update((f, g))
    return dict(hits)


def main(write):
    tab = [('d', 'T', 'unique_t', 'incidences_by_factorial', 'leading_count')]
    cross = [('d', 't', 'distinct_factorials')]
    weights = [('d', 'n_group', 'factorial', 'orbits_at_F', 'total_orbits')]
    reprs = defaultdict(set)
    groups = defaultdict(lambda: defaultdict(set))
    for r in read_csv('representations.csv'):
        d, n, x, t = map(int, (r['d'], r['n'], r['x'], r['t']))
        if d > 0:
            f = factorial(n)
            reprs[d].add((f, x, t))
            groups[d][f].add(n)
    for row in read_csv('square_classes.csv'):
        d = int(row['d'])
        if d < 0:
            continue
        unit = int(row['unit_u']), int(row['unit_v'])
        seed = reprs[d]
        hs = Counter(f for f, x, t in seed)
        for f in sorted(hs):
            indx = ' '.join(map(str, sorted(groups[d][f])))
            weights.append((d, indx, f, hs[f], len(seed)))
        # For two different factorials, 2t < y+x <= (y+x)(y-x)=G-F.
        collision_bound = (max(hs)-min(hs))//2
        all_hits = orbit_values(d, unit, seed, max(collision_bound, max(SIZES)))
        overlaps = {t: fs for t, fs in all_hits.items() if len(fs) > 1}
        assert all(2*t < max(fs)-min(fs) for t, fs in overlaps.items())
        for t, fs in sorted(overlaps.items()):
            cross.append((d, t, ' '.join(map(str, sorted(fs)))))
        if d == 2:
            assert overlaps == divisor_overlaps_two(hs)
        # Independent census of every index up to the analytic/finite local upper index.
        ys = {factorial(n) for n in range(int(row['local_max'])+1)}
        brute = {}
        for t in range(1, 10001):
            fs = {f for f in ys if isqrt(f+d*t*t)**2 == f+d*t*t}
            if fs:
                brute[t] = fs
        assert brute == {t: fs for t, fs in all_hits.items() if t <= 10000}
        u, v = unit
        for T in SIZES:
            counts = Counter(f for t, fs in all_hits.items() if t<=T for f in fs)
            num = sum(t<=T for t in all_hits)
            inc = ' '.join(str(counts[f]) for f in sorted(hs))
            est = len(seed)*log(T)/log(u+v*sqrt(d))
            tab.append((d, T, num, inc, format(est, '.6f')))
    export('probability.csv', tab, write)
    export('probability_weights.csv', weights, write)
    export('overlaps.csv', cross, write)
    print(len(tab)-1, 'finite sample counts;', len(cross)-1, 'overlaps over all positive t')
    print([x for x in tab if x[0]==2], [x for x in cross if x[0]==2])


if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    main(parser.parse_args().write)
