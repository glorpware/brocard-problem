"""Verify the entire certificate table by different arithmetic from the search."""
import csv
import sys
from collections import defaultdict
from math import factorial, isqrt
from pathlib import Path

def verify(path):
    groups = defaultdict(list)
    squares = []
    count = 0
    with path.open(newline="") as stream:
        for expected, row in enumerate(csv.DictReader(stream), 4):
            n = int(row["n"])
            assert n == expected
            if row["prime_witness"]:
                q = int(row["prime_witness"])
                assert q > n and q-n == int(row["offset"])
                groups[q].append(n)
            else:
                value = factorial(n) + 1
                assert isqrt(value) ** 2 == value
                squares.append(n)
            count += 1
    for q, entries in groups.items():
        assert all(q % j for j in range(2, isqrt(q) + 1))
        least = min(entries)
        # Compute least! via the product of the omitted terminal factors.
        tail = 1
        for j in range(least+1, q):
            tail = (tail*j) % q
        current = -pow(tail, -1, q) % q
        required = set(entries)
        for n in range(least, max(entries)+1):
            if n in required:
                assert pow(current+1, (q-1)//2, q) == q-1
            current = current * (n+1) % q
    print(f"Verified {count-len(squares)} prime certificates and exact squares at {squares}.")

if __name__ == "__main__":
    verify(Path(sys.argv[1]))
