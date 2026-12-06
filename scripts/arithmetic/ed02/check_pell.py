#!/usr/bin/env python3
"""Independent Python check with direct convergent norms and Legendre valuations."""
import argparse
import csv
from math import factorial, isqrt, prod
from pathlib import Path
from random import Random


def squarefree_part(n, primes):
    def valuation(p):
        q, e = n, 0
        while q:
            q //= p
            e += q
        return e
    return prod(p for p in primes if p <= n and valuation(p)%2)


def direct(d, cutoff):
    a0 = isqrt(d)
    a, m, den = a0, 0, 1
    pp, p, qq, q = 0, 1, 1, 0
    while True:
        pp, p = p, a*p + pp
        qq, q = q, a*q + qq
        if p > cutoff:
            return None
        if p*p - d*q*q == 1:
            return p,q
        m = den*a - m
        den = (d-m*m) // den
        a = (a0+m) // den


def main(file):
    with file.open() as f:
        rows = {int(row["n"]):row for row in csv.DictReader(f)}
    start, stop = min(rows), max(rows)
    assert list(sorted(rows)) == list(range(start,stop+1))
    primes = [p for p in range(2,stop+1) if all(p % q for q in range(2,isqrt(p)+1))]
    # Comparing direct norms is expensive at the extreme high end.
    cases = set(range(start,min(200,stop)+1))
    cases.update(Random(398).sample(sorted(rows),min(16,len(rows))))
    cases.add(stop)
    for n in sorted(cases):
        fac = factorial(n)
        d = squarefree_part(n,primes)
        y = isqrt(fac//d)
        assert d*y*y == fac and int(rows[n]["radicand_bits"]) == d.bit_length()
        m = isqrt(fac+1)
        assert int(rows[n]["square"]) == (m*m == fac + 1)
        solution = direct(d,m)
        x1 = rows[n]["x1_within_bound"]
        y1 = rows[n]["y1_within_bound"]
        assert solution == ((int(x1),int(y1)) if x1 else None), n
    print(f"Cross-checked {len(cases)} radicands and bounded fundamental solutions in {start}..{stop}.")
    print("Additional indices beyond 200:",*[n for n in sorted(cases) if n>200])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv",type=Path)
    main(parser.parse_args().csv)
