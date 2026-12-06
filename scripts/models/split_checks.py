"""Splits u v = n!/4 into coprime factors with max/min <= 1 + 1/M.

A second implementation for edition XI's bands.csv and prefix.csv. The prime blocks are
halved differently (small primes together) and moving pointers replace bisection. Band
rows are counted by the four sides of the blocks of 2 and 3; for prefix rows, which
have M = n^2, every qualifying u is listed and side patterns are read from the list.

Reads bands.csv and prefix.csv; writes split_checks.csv.
"""

import csv
from math import factorial, isqrt
from pathlib import Path


def blocks_of_quarter_factorial(n: int) -> tuple[list[int], list[int]]:
    """The primes up to n and the full prime-power blocks of n!/4."""
    primes = [p for p in range(2, n + 1) if all(p % q for q in range(2, p))]
    rest = factorial(n) // 4
    blocks = []
    for p in primes:
        block = 1
        while rest % p == 0:
            rest //= p
            block *= p
        blocks.append(block)
    assert rest == 1
    return primes, blocks


def all_products(blocks: list[int]) -> list[int]:
    """Every product of a subset of the blocks, sorted."""
    values = [1]
    for block in blocks:
        values += [v * block for v in values]
    return sorted(values)


def qualifying(n: int, m: int) -> tuple[list[int], list[int]]:
    """The primes and every u in the band, for ordered splits u v = n!/4."""
    primes, blocks = blocks_of_quarter_factorial(n)
    half_value = factorial(n) // 4
    low = isqrt((half_value * m - 1) // (m + 1)) + 1
    high = isqrt(half_value * (m + 1) // m)
    cut = len(blocks) // 2
    left = all_products(blocks[:cut])
    right = all_products(blocks[cut:])
    found = []
    start = len(right)
    for a in left:
        while start > 0 and right[start - 1] * a >= low:
            start -= 1
        position = start
        while position < len(right) and right[position] * a <= high:
            found.append(a * right[position])
            position += 1
    for u in found:
        v = half_value // u
        assert u * v == half_value
        assert max(u, v) * m <= min(u, v) * (m + 1)
    return primes, found


def band_counts(n: int, m: int) -> tuple[int, int, int]:
    """(number of primes, splits in the band, those with 2 and 3 on the same side)."""
    primes, blocks = blocks_of_quarter_factorial(n)
    half_value = factorial(n) // 4
    low = isqrt((half_value * m - 1) // (m + 1)) + 1
    high = isqrt(half_value * (m + 1) // m)
    two, three, *others = blocks
    cut = len(others) // 2
    left = all_products(others[:cut])
    right = all_products(others[cut:])
    total = same = 0
    for forced, agrees in ((1, 1), (two, 0), (three, 0), (two * three, 1)):
        floor = (low + forced - 1) // forced
        ceiling = high // forced
        first = last = len(right)
        count = 0
        for a in left:
            while first > 0 and right[first - 1] * a >= floor:
                first -= 1
            while last > 0 and right[last - 1] * a > ceiling:
                last -= 1
            count += last - first
        total += count
        same += agrees * count
    return len(primes), total, same


def pattern_counts(primes: list[int], found: list[int], through: int) -> int:
    """How many side patterns of the primes up to `through` occur."""
    small = [p for p in primes if p <= through]
    return len({tuple(u % p == 0 for p in small) for u in found})


def main() -> None:
    """Check both tables and write the totals."""
    rows = []
    with Path("bands.csv").open(newline="") as handle:
        bands = list(csv.DictReader(handle))
    for row in bands:
        n, m = int(row["n"]), int(row["M"])
        size, total, same = band_counts(n, m)
        expected = (int(row["band_count"]), int(row["same_side_2_and_3"]))
        assert (total, same) == expected, (n, m)
        assert 2**size == int(row["ordered_splits"])
        rows.append((n, m, total, same))
    with Path("prefix.csv").open(newline="") as handle:
        prefixes = list(csv.DictReader(handle))
    for row in prefixes:
        n, m = int(row["n"]), int(row["M"])
        assert m == n * n
        primes, found = qualifying(n, m)
        if n in {r[0] for r in rows}:
            same = sum((u % 2 == 0) == (u % 3 == 0) for u in found)
            assert (n, m, len(found), same) in rows, n
        missing = int(row["first_missing_pattern_prime"])
        total = int(row["total_patterns_at_failure"])
        assert pattern_counts(primes, found, missing) == int(
            row["distinct_patterns_at_failure"]
        ), n
        previous = int(row["every_pattern_through_prime"])
        if previous:
            assert pattern_counts(primes, found, previous) == total // 2, n
        forced = row["largest_forced_prime"]
        if forced:
            small = [p for p in primes if p <= int(forced)]
            count = sum(all(u % p == 0 for p in small) for u in found)
            assert count == int(row["max_prefix_count_with_side_label"]), n
            beyond = int(row["first_infeasible_prime"])
            small = [p for p in primes if p <= beyond]
            assert not any(all(u % p == 0 for p in small) for u in found), n
    with Path("split_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("n", "M", "band_count", "same_side_2_and_3"))
        writer.writerows(rows)
    print(f"{len(bands)} band rows and {len(prefixes)} prefix rows agree")
    print("n = 150, M = 22500:", rows[-1][2:])


if __name__ == "__main__":
    main()
