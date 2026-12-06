"""Residues of g(t) = t^2 + 3t + 1 that are square roots of 1 modulo n!, 4 <= n <= 9.

Two counts of the parameters t modulo n! with g(t)^2 = 1: a walk over a complete period,
and the product over prime powers of counts taken modulo each prime power (Chinese
remainder theorem). Compares with edition XI's fibers.csv.

Writes quartet_checks.csv.
"""

import csv
from collections import Counter
from math import factorial
from pathlib import Path

THROUGH = 9


def prime_power_parts(value: int) -> list[tuple[int, int]]:
    """The pairs (p, p^e) exactly dividing value."""
    found = []
    p = 2
    while value > 1:
        block = 1
        while value % p == 0:
            value //= p
            block *= p
        if block > 1:
            found.append((p, block))
        p += 1
    return found


def fibers(modulus: int) -> Counter[int]:
    """How many t modulo `modulus` give each square root of 1."""
    counts: Counter[int] = Counter()
    for t in range(modulus):
        m = (t * t + 3 * t + 1) % modulus
        if (m * m - 1) % modulus == 0:
            counts[m] += 1
    return counts


def main() -> None:
    """Count both ways, compare with the reference and write the table."""
    rows = []
    for n in range(4, THROUGH + 1):
        modulus = factorial(n)
        whole = fibers(modulus)
        roots = sum((m * m - 1) % modulus == 0 for m in range(modulus))
        assert len(whole) == roots, n
        primes = [p for p, _ in prime_power_parts(modulus)]
        assert roots == 2 ** (len(primes) + 1), n
        total, smallest, largest = 1, 1, 1
        for _, block in prime_power_parts(modulus):
            local = fibers(block)
            total *= sum(local.values())
            smallest *= min(local.values())
            largest *= max(local.values())
        counts = (sum(whole.values()), min(whole.values()), max(whole.values()))
        assert counts == (total, smallest, largest), n
        rows.append((n, modulus, roots, *counts))
    assert rows[-1][3] == rows[-1][2] ** 2
    with Path("fibers.csv").open(newline="") as handle:
        reference = [tuple(map(int, row)) for row in list(csv.reader(handle))[1:]]
    assert rows == reference
    with Path("quartet_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("n", "factorial", "root_classes", "parameter_classes",
                         "minimum_fiber", "maximum_fiber"))  # fmt: skip
        writer.writerows(rows)
    print(f"4 <= n <= {THROUGH}: both counts agree; at n = 9 they are 32 and 1024")


if __name__ == "__main__":
    main()
