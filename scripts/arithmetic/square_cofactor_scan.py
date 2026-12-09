"""Enumerate n! = s^2 (x^2 - 1) by two exact Pell algorithms and divisors.

Method A expands the quadratic irrational sqrt(D), where n! = D Y^2,
finds its first positive Pell solution within y <= Y, and generates unit
powers.  Method B instead expands the *rational* number

    floor(sqrt(D (8 Y^2)^2)) / (8 Y^2)

by the Euclidean algorithm, and checks its convergents directly.  If
x^2 - D y^2 = 1 and y <= Y, this rational number differs from x/y by
less than (1/(2 sqrt(2)) + 1/8)/y^2 < 1/(2 y^2).  Legendre's
convergent criterion therefore ensures that Method B finds every such
solution.  The two methods use distinct squarefree decompositions.

Both large-range algorithms use the Pell-convergent completeness theorem.
The third method is independent of Pell theory: it enumerates every square
divisor s^2 of n! and directly tests n!/s^2 + 1 for being a square.  This
is practical only on the smaller range selected by --divisor-limit.

No floating-point operations or external packages are used.  Output is a
compact JSON record of the complete range, solutions and agreement hashes.
An empty list at an index is a finite computational result, not an
asymptotic assertion.

    python scripts/arithmetic/square_cofactor_scan.py --limit 5000 \
        --divisor-limit 50 --output /absolute/path/results.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

Pair = tuple[int, int]


def primes_up_to(limit: int) -> list[int]:
    """Return the primes through limit by a sieve."""
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes(len(range(p * p, limit + 1, p)))
    return [p for p in range(2, limit + 1) if sieve[p]]


def factorial_split(n: int, primes: list[int]) -> tuple[int, int, list[Pair]]:
    """Build D,Y and the prime exponents of Y using Legendre's formula."""
    d, y = 1, 1
    square_exponents: list[Pair] = []
    for p in primes:
        if p > n:
            break
        q, exponent = n, 0
        while q:
            q //= p
            exponent += q
        if exponent % 2:
            d *= p
        half = exponent // 2
        if half:
            y *= p**half
            square_exponents.append((p, half))
    return d, y, square_exponents


def update_split(n: int, d: int, y: int, exponents: dict[int, int]) -> tuple[int, int]:
    """Multiply an existing factorial split by n via trial factorization."""
    remaining, p = n, 2
    while p * p <= remaining:
        while remaining % p == 0:
            remaining //= p
            exponents[p] = exponents.get(p, 0) + 1
            if exponents[p] % 2:
                d *= p
            else:
                d //= p
                y *= p
        p += 1
    if remaining > 1:
        p = remaining
        exponents[p] = exponents.get(p, 0) + 1
        if exponents[p] % 2:
            d *= p
        else:
            d //= p
            y *= p
    return d, y


def has_unit_norm(x: int, y: int, d: int) -> bool:
    """Test norm one, using a necessary small residue before big squarings."""
    # This exact prefilter cannot discard a norm-one point.  It only avoids
    # most expensive squarings of convergents with thousands of digits.
    if (((x & 63) ** 2 - (d & 63) * (y & 63) ** 2) & 63) != 1:
        return False
    return x * x - d * y * y == 1


def quadratic_pell(d: int, target_y: int) -> tuple[list[Pair], int]:
    """Return all (s,x) with D Y^2=s^2(x^2-1), by unit powers."""
    if d <= 1 or target_y < 1 or math.isqrt(d) ** 2 == d:
        raise ValueError("D must be a positive nonsquare and Y must be positive")
    a0 = math.isqrt(d)
    offset, denominator, a = 0, 1, a0
    p0, p1, q0, q1 = 0, 1, 1, 0
    steps = 0
    while True:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        steps += 1
        if q1 > target_y:
            return [], steps
        if has_unit_norm(p1, q1, d):
            break
        offset = denominator * a - offset
        numerator = d - offset * offset
        if numerator <= 0 or numerator % denominator:
            raise AssertionError("invalid quadratic complete quotient")
        denominator = numerator // denominator
        a = (a0 + offset) // denominator
    # Every later Pell denominator is a multiple of the fundamental one.
    if target_y % q1:
        return [], steps
    fundamental_x, fundamental_y = p1, q1
    x, y = p1, q1
    pairs: list[Pair] = []
    while y <= target_y:
        if target_y % y == 0:
            pairs.append((target_y // y, x))
        x, y = (
            x * fundamental_x + d * y * fundamental_y,
            x * fundamental_y + y * fundamental_x,
        )
    return sorted(pairs), steps


def rational_pell(d: int, target_y: int) -> tuple[list[Pair], int]:
    """Enumerate the same pairs via an exact rational square-root bracket."""
    if d <= 1 or target_y < 1 or math.isqrt(d) ** 2 == d:
        raise ValueError("D must be a positive nonsquare and Y must be positive")
    scale = 8 * target_y * target_y
    numerator = math.isqrt(d * scale * scale)
    denominator = scale
    p0, p1, q0, q1 = 0, 1, 1, 0
    pairs: list[Pair] = []
    steps = 0
    while denominator:
        a, remainder = divmod(numerator, denominator)
        numerator, denominator = denominator, remainder
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        steps += 1
        if q1 > target_y:
            break
        if has_unit_norm(p1, q1, d) and target_y % q1 == 0:
            pairs.append((target_y // q1, p1))
    return sorted(pairs), steps


def square_divisors(factorial: int, square_exponents: list[Pair]) -> list[Pair]:
    """Enumerate all square divisors and directly check their residuals."""
    divisors = [1]
    for p, exponent in square_exponents:
        previous = divisors
        divisors = []
        power = 1
        for _ in range(exponent + 1):
            divisors.extend(value * power for value in previous)
            power *= p
    pairs: list[Pair] = []
    for s in divisors:
        quotient, remainder = divmod(factorial, s * s)
        if remainder:
            raise AssertionError("generated a non-square-divisor")
        x = math.isqrt(quotient + 1)
        if x >= 2 and x * x == quotient + 1:
            pairs.append((s, x))
    return sorted(pairs)


def scan(
    limit: int, divisor_limit: int = 50, progress_every: int = 0
) -> dict[str, object]:
    """Check both Pell algorithms at every n and direct divisors in a prefix."""
    if limit < 4:
        raise ValueError("limit must be at least 4")
    if divisor_limit < 4 or divisor_limit > limit:
        raise ValueError("divisor_limit must lie between 4 and limit")
    if progress_every < 0:
        raise ValueError("progress_every must be nonnegative")
    # An unexpected large solution must be recordable, however many digits it has.
    sys.set_int_max_str_digits(0)
    primes = primes_up_to(limit)
    d_incremental, y_incremental, factorial = 1, 1, 1
    exponents: dict[int, int] = {}
    digest_a, digest_b, digest_divisors = (hashlib.sha256() for _ in range(3))
    all_solutions: list[dict[str, int]] = []
    total_steps_a, total_steps_b, maximum_count = 0, 0, 0
    for n in range(1, limit + 1):
        factorial *= n
        d_incremental, y_incremental = update_split(
            n, d_incremental, y_incremental, exponents
        )
        if n < 4:
            continue
        d_legendre, y_legendre, square_exponents = factorial_split(n, primes)
        if (d_legendre, y_legendre) != (d_incremental, y_incremental):
            raise AssertionError(f"squarefree decompositions disagree at n={n}")
        if d_legendre * y_legendre * y_legendre != factorial:
            raise AssertionError(f"factorial decomposition fails at n={n}")
        pairs_a, steps_a = quadratic_pell(d_incremental, y_incremental)
        pairs_b, steps_b = rational_pell(d_legendre, y_legendre)
        if pairs_a != pairs_b:
            raise AssertionError(f"Pell algorithms disagree at n={n}")
        for s, x in pairs_a:
            if s < 1 or x < 2 or s * s * (x * x - 1) != factorial:
                raise AssertionError(f"false solution at n={n}")
            all_solutions.append({"n": n, "s": s, "x": x})
        if n <= divisor_limit:
            direct = square_divisors(factorial, square_exponents)
            if direct != pairs_a:
                raise AssertionError(f"direct divisor check disagrees at n={n}")
            digest_divisors.update(f"{n}:{direct}\n".encode())
        digest_a.update(f"{n}:{pairs_a}\n".encode())
        digest_b.update(f"{n}:{pairs_b}\n".encode())
        total_steps_a += steps_a
        total_steps_b += steps_b
        maximum_count = max(maximum_count, len(pairs_a))
        if progress_every and n % progress_every == 0:
            print(f"Checked n={n}; {len(all_solutions)} solutions.", flush=True)
    return {
        "schema": "square-cofactor-scan-v1",
        "equation": "n! = s^2 (x^2 - 1), s >= 1, x >= 2",
        "range": {"start": 4, "end": limit, "count": limit - 3},
        "direct_divisor_range": {"start": 4, "end": divisor_limit},
        "algorithms": {
            "quadratic_irrational_cf_and_unit_powers": {
                "convergent_steps": total_steps_a,
                "result_sha256": digest_a.hexdigest(),
            },
            "rational_bracket_euclidean_cf": {
                "convergent_steps": total_steps_b,
                "result_sha256": digest_b.hexdigest(),
            },
            "direct_square_divisors": {
                "result_sha256": digest_divisors.hexdigest(),
            },
        },
        "independence_scope": (
            "The two full-range arithmetic algorithms share Pell-convergent "
            "completeness. The direct square-divisor prefix does not use Pell theory."
        ),
        "solution_count": len(all_solutions),
        "nonempty_index_count": len({row["n"] for row in all_solutions}),
        "maximum_solutions_at_one_index": maximum_count,
        "solutions": all_solutions,
    }


def main(argv: list[str] | None = None) -> int:
    """Write the complete finite scan to the requested JSON output path."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=5000)
    parser.add_argument("--divisor-limit", type=int, default=50)
    parser.add_argument("--progress-every", type=int, default=500)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = scan(args.limit, args.divisor_limit, args.progress_every)
    except ValueError as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        f"Agreed at all {args.limit - 3} indices; "
        f"{result['solution_count']} solutions; "
        f"direct divisor agreement through {args.divisor_limit}."
    )
    print(f"Output: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
