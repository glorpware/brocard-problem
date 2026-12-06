"""Necessary Wilson-tail conditions for a square just below a hypothetical Brown root."""
import csv
from collections import Counter
from math import isqrt
from pathlib import Path

def primes_up_to(limit):
    primes = bytearray([1]) * (limit + 1)
    primes[:2] = b'\0\0'
    for p in range(2, isqrt(limit) + 1):
        if primes[p]:
            primes[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p in range(2, limit + 1) if primes[p]]

def candidates(low, high):
    pairs = []
    for p in primes_up_to(high):
        if p % 8 not in (5, 7):
            continue
        residue = 1
        for k in range(1, min(p - 1, high - p) + 1):
            residue = residue*k % p
            if k >= 2 and p + k >= low and residue == p-2:
                pairs.append((p+k, p, p+1, k))
    return sorted(pairs)

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    rows = candidates(1001, 20000)
    freq = Counter(n for n, p, s, k in rows)
    with (root / "wilson_tail.csv").open("w") as handle:
        writer = csv.writer(handle)
        writer.writerow(("n", "p", "lower_square_distance", "tail_length"))
        writer.writerows(rows)
    print("Pairs", len(rows), "indices with any surviving distance", len(freq))
    print("Counts by surviving distances", sorted(Counter(freq.get(n, 0) for n in range(1001, 20001)).items()))
