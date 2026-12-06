"""Exact tests for the even-Pell-index quartic 4*t^2*(t^2-1) = n!.
Run with Python 3.10+; only the standard library is needed.
"""
import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path


def smallest_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, math.isqrt(limit) + 1):
        if factors[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if factors[multiple] == multiple:
                    factors[multiple] = p
    return factors


def advance_blocks(value, smallest, exponents, even, odd):
    while value > 1:
        p = smallest[value]
        change = 0
        while value % p == 0:
            value //= p
            change += 1
        before = exponents.get(p, 0)
        after = before + change
        if before % 2 == after % 2:
            if after % 2:
                odd *= p ** change
            else:
                even *= p ** change
        else:
            old_block = p ** before
            new_block = old_block * p ** change
            if before % 2:
                odd //= old_block
                even *= new_block
            else:
                even //= old_block
                odd *= new_block
        exponents[p] = after
    return even, odd


def direct(four_n):
    m = math.isqrt(four_n + 1)
    if m * m != four_n + 1 or m % 2 == 0:
        return False
    upper = (m + 1) // 2
    return math.isqrt(upper) ** 2 == upper


def test_digits(even, odd):
    # M=EO; the square upper factor must divide E.
    if even <= odd:
        return "upper_too_small", False
    # A carry becomes possible only when r=z^2 >= O.
    if even >= odd ** 3 + odd:
        return "carry_range", None
    q, r = divmod(even, odd)
    if r == 0 or q != r * r:
        return "digit_identity_fails", False
    if math.isqrt(r) ** 2 != r:
        return "low_digit_nonsquare", False
    return "quartic_solution", True


def run(limit, directory):
    directory.mkdir(parents=True, exist_ok=True)
    # 3! / 4 is not integral; begin with 4! / 4 = 2*3.
    smallest = smallest_factors(limit)
    powers = {2: 1, 3: 1}
    even, odd, factorial = 1, 6, 24
    counts = Counter()
    cases = []
    with (directory / "index_two.csv").open("w", newline="") as stream:
        out = csv.writer(stream)
        out.writerow(["n", "even_block_bits", "odd_block_bits", "test", "direct_quartic"])
        for n in range(4, limit + 1):
            if n > 4:
                even, odd = advance_blocks(n, smallest, powers, even, odd)
                factorial *= n
            if n <= 100 or n % 200 == 0:
                assert even * odd * 4 == factorial == math.factorial(n)
                assert math.gcd(even, odd) == 1 and math.isqrt(even) ** 2 == even
                for p, exponent in powers.items():
                    probe, count = n, -2 if p == 2 else 0
                    while probe:
                        probe //= p
                        count += probe
                    assert count == exponent
            outcome, prediction = test_digits(even, odd)
            actual = direct(factorial)
            assert prediction is None or prediction == actual
            counts[outcome] += 1
            if actual:
                cases.append(n)
            out.writerow([n, even.bit_length(), odd.bit_length(), outcome, int(actual)])
    summary = {"interval": [4, limit], "counts": dict(counts), "quartic_indices": cases}
    (directory / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10000)
    parser.add_argument("--output", type=Path, default=Path("."))
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("limit must be at least 4")
    run(args.limit, args.output)
