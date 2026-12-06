"""Verify the two Wilson edges against the complete supplied list of candidates."""
import csv
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def first_factorial_at_least(target):
    j, value = 0, 1
    while value < target:
        j += 1
        value *= j
    return j

def thresholds(n):
    # p >= floor(n/2)+1, so 2*j! >= floor(n/2) and k! >= floor(n/2)-1.
    half = n // 2
    return first_factorial_at_least((half + 1)//2), first_factorial_at_least(half - 1)

def check():
    with (ROOT / "wilson_tail.csv").open() as f:
        cases = list(csv.DictReader(f))
    for row in cases:
        n, p, s, k = map(int, row.values())
        j = p-1-k
        product = 1
        for i in range(2, j+1):
            product = product*i % p
        assert (2*product-(-1)**j) % p == 0
        low, high = thresholds(n)
        assert j >= low and k >= high
        assert n+3+low <= 2*s and s <= n+1-high
    print(f"Reflected Wilson and both bounds verified on {len(cases)} candidate pairs.")
    for n in (1001, 10**6, 10**15, 2**256):
        j, k = thresholds(n)
        assert 2*factorial(j) >= n//2 and factorial(k) >= n//2-1
        print(n, j, k)

if __name__ == "__main__":
    check()
