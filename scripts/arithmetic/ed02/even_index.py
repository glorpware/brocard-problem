#!/usr/bin/env python3
"""Exact upper bounds for the upper square factor at an even Pell index."""
import argparse
import csv
from math import isqrt, prod
from pathlib import Path


def least_prime_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] != p:
            continue
        for multiple in range(p*p, limit + 1, p):
            if factors[multiple] == multiple:
                factors[multiple] = p
    return factors


def locally_eligible(p, e, d):
    if p == 2:
        return d % 8 == (3 if e == 2 else 7)
    return pow((-d) % p, (p - 1) // 2, p) == 1


def scan(limit, output):
    least = least_prime_factors(limit)
    factorial = d = 1
    exponents = {}
    writer = csv.writer(output)
    writer.writerow(("n", "upper_square_blocks", "local_blocks", "mass_excludes",
                     "local_mass_excludes", "residue_bound_excludes", "unique_residue",
                     "exact_remainder_excludes", "is_even_index_solution"))
    for n in range(2, limit + 1):
        factorial *= n
        left = n
        while left > 1:
            p = least[left]
            left //= p
            if exponents.get(p, 0) % 2:
                d //= p
            else:
                d *= p
            exponents[p] = exponents.get(p, 0) + 1
        if n < 4:
            continue
        normalized = factorial // 4
        even = [(p,e - (2 if p == 2 else 0)) for p,e in exponents.items() if e % 2 == 0]
        even = [(p,e) for p,e in even if e > 0]
        eligible = [(p,e) for p,e in even if locally_eligible(p,e,d)]
        mass = prod(p**e for p,e in even)
        local_mass = prod(p**e for p,e in eligible)
        mass_excludes = mass * mass <= normalized
        local_excludes = local_mass * local_mass <= normalized
        complement = normalized // local_mass
        # b=local_mass/h and a=complement*h give h == local_mass modulo complement.
        residue = local_mass % complement or complement
        unique = local_mass <= complement**3
        at_residue = complement*residue*residue + residue
        residue_excludes = at_residue > local_mass
        exact_excludes = (local_excludes or residue_excludes or
                          (unique and (at_residue != local_mass or isqrt(residue)**2 != residue)))
        m = isqrt(factorial + 1)
        even_index = int(m*m == factorial+1 and isqrt((m+1)//2)**2 == (m+1)//2)
        if even_index:
            b = (m+1)//2
            assert local_mass % b == 0 and not exact_excludes
        writer.writerow((n,len(even),len(eligible),int(mass_excludes),int(local_excludes),int(residue_excludes),
                         int(unique),int(exact_excludes),even_index))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("limit must be at least four")
    with args.csv.open("w", newline="") as output:
        scan(args.limit,output)
