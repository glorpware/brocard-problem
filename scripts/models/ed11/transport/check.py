"""Exact root transport and extinction for factorial indices 4..110 (standard library)."""

import argparse
import csv
from functools import lru_cache
from io import StringIO
from math import factorial, isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPPER = 110


@lru_cache(maxsize=None)
def modulus(n):
    return factorial(n) // 4


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def crt_roots(mod, bound):
    """Each prime power of mod is assigned the residue 0 or -1."""
    blocks = []
    rest = mod
    for p in range(2, bound + 1):
        block = 1
        while rest % p == 0:
            block *= p
            rest //= p
        if block > 1:
            blocks.append(block)
    assert rest == 1 and prod(blocks) == mod
    roots = [0]
    for block in blocks:
        cofactor = mod // block
        unit = cofactor * pow(cofactor, -1, block)
        roots.extend([(x - unit) % mod for x in roots])
    return sorted(roots)


def lift(roots, n):
    """All canonical roots at n, from those at n-1."""
    old = modulus(n - 1)
    if is_prime(n):
        assert (4 * old + 1) % n == 0
        digits = lambda x: (4*x % n, 4*(x+1) % n)
    elif old % n == 0:
        def digits(x):
            height = x * (x + 1) // old
            return ((-height * (2*x + 1)) % n,)
    else:
        assert n == 8
        def digits(x):
            return [t for t in range(n) if (x+t*old)*(x+t*old+1) % (n*old) == 0]
    return sorted(x + t*old for x in roots for t in digits(x))


def rows():
    root_sets = {}
    anchor = 4
    roots = crt_roots(modulus(4), 4)
    for n in range(4, UPPER+1):
        target = modulus(n)
        while modulus(anchor)**2 < target:
            anchor += 1
            roots = lift(roots, anchor)
        if anchor not in root_sets:
            assert roots == crt_roots(modulus(anchor), anchor)
            root_sets[anchor] = True
        bound = (isqrt(1+4*target) - 1) // 2
        assert bound*(bound+1) <= target < (bound+1)*(bound+2)
        assert bound < modulus(anchor)
        alive = [x for x in roots if 0 < x <= bound]
        counts = [len(alive)]
        for j in range(anchor+1, n+1):
            alive = [x for x in alive if x*(x+1) % modulus(j) == 0]
            counts.append(len(alive))
        # Independent backwards check: each candidate's last nonempty stage is
        # obtained by removing successive factors from its integer height.
        histogram = [0]*len(counts)
        for x in roots:
            if x == 0 or x > bound:
                continue
            height = x*(x+1) // modulus(anchor)
            stage = anchor
            while stage < n and height % (stage+1) == 0:
                height //= stage+1
                stage += 1
            histogram[stage-anchor] += 1
        cumulative = 0
        for i in reversed(range(len(counts))):
            cumulative += histogram[i]
            assert cumulative == counts[i]
        hits = [bound] if bound*(bound+1) == target else []
        assert alive == hits
        first_empty = anchor+counts.index(0) if 0 in counts else None
        yield (n,anchor,len(roots),len(roots)//2,bound,counts[0],
               first_empty if first_empty is not None else '',
               n-first_empty if first_empty is not None else '',len(hits),
               '/'.join(map(str,counts)))


def horizon_rows():
    roots = crt_roots(modulus(4), 4)
    for h in range(4, 69):
        if h != 4:
            roots = lift(roots, h)
        # Recheck the two case studies independently of the lifting recurrence.
        if h in (62, 68):
            assert roots == crt_roots(modulus(h), h)
        r = roots[1]
        least_product = r*(r+1)
        assert least_product % modulus(h) == 0
        last_excluded = h-1
        while modulus(last_excluded+1) < least_product:
            last_excluded += 1
        yield h, len(roots), r, least_product//modulus(h), last_excluded


def record(path, headings, records, write):
    output = StringIO(newline='')
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(headings)
    writer.writerows(records)
    if write:
        path.write_text(output.getvalue())
    else:
        assert path.read_text() == output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    data = list(rows())
    record(ROOT/'filtration.csv',
           ['n','anchor','canonical_roots','reflection_pairs','endpoint',
            'initial_positive_candidates','first_empty_level','levels_before_n',
            'hits','survivors_per_level'],data,args.write)
    horizons = list(horizon_rows())
    record(ROOT/'horizons.csv',['anchor','canonical_roots','first_root','height','last_excluded'],
           horizons,args.write)
    print('Example horizons:', [row for row in horizons if row[0] in (62,68)])
    examples = [r for r in data if r[0] in (4,5,7,8,10,20,50,80,100,110)]
    for r in examples:
        print(r[0],r[1],r[5],r[6],r[8],r[9][:40])
    print('Max extra levels after anchor until extinction:',
          max(r[6]-r[1] for r in data if r[6] != ''))


if __name__ == '__main__':
    main()
