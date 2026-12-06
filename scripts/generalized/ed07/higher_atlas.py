"""Complete higher-power atlas in |A|<=200, with the analytic uniform cutoff."""
import csv
from math import factorial, isqrt, lcm
from pathlib import Path

from shift_atlas import RADIUS, collect, iroot, signed_power, valuations

HERE = Path(__file__).resolve().parent
LIMIT = 27182


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def exceptional_pairs(radius):
    for a in range(-radius, radius+1):
        h = abs(a)
        if h < 2:
            continue
        factors = valuations(h)
        for k in range(3, h.bit_length()):
            if signed_power(a,k,factors):
                yield a,k


def main():
    _, local = collect(RADIUS)
    rows = {row for row in local if row[2] >= 3}
    pairs = list(exceptional_pairs(RADIUS))
    step = lcm(*(k for _,k in pairs))
    candidates = {pair: set(range(LIMIT+1)) for pair in pairs}
    logs = []
    j = LIMIT//step
    # With p=1 mod every k, a single sieve can handle every exceptional shift.
    while any(len(c)>8 for c in candidates.values()):
        j += 1
        p = j*step+1
        if not is_prime(p):
            continue
        facts = [1]*(LIMIT+1)
        for n in range(2,LIMIT+1):
            facts[n] = facts[n-1]*n%p
        allowed = {k:{pow(x,k,p) for x in range(p)} for _,k in pairs}
        for pair, c in candidates.items():
            a,k = pair
            before = len(c)
            candidates[pair] = {n for n in c if (facts[n]+a)%p in allowed[k]}
            logs.append((a,k,p,before,len(candidates[pair])))
    extra = []
    for (a,k), c in candidates.items():
        for n in c:
            v = factorial(n)+a
            if abs(v) < 2 or (v < 0 and k%2 == 0):
                continue
            r = iroot(abs(v),k)
            assert r**k <= abs(v) < (r+1)**k
            if r**k == abs(v):
                for base in ([r,-r] if k%2 == 0 else [r if v>0 else -r]):
                    extra.append((a,n,k,base))
    rows.update(extra)
    for name, header, data in [
        ('higher_solutions.csv',['shift','index','exponent','base'],sorted(rows)),
        ('exceptional_sieve.csv',['shift','exponent','prime','before','after'],logs)
    ]:
        with (HERE/name).open('w',newline='') as f:
            w=csv.writer(f)
            w.writerow(header)
            w.writerows(data)
    triples = sorted({r[:3] for r in rows})
    print('perfect-shift pairs sieved:',pairs)
    print('perfect-shift hits',sorted(extra))
    print('signed higher solutions:',len(rows),' distinct triples:',len(triples))
    print('all higher hits at n>=7:',[r for r in sorted(rows) if r[1]>=7])
    print('maximal n, exponent:',max(x[1] for x in rows),max(x[2] for x in rows))
    print('number of distinct shifts with a higher solution:',len({r[0] for r in rows}))


if __name__=='__main__':
    main()
