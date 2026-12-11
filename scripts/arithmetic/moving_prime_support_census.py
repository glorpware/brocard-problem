#!/usr/bin/env python3
"""Exact independent checks for moving prescribed primes in smooth neighbours.

No external packages, floating-point comparisons, heuristic factoring, or assumed
primality. The bounded-height census and the complete low-index rank-one census
are deliberately separate. A census is finite evidence, not an asymptotic proof.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from math import factorial, isqrt, prod

# --- Helpers --- #


################################################################
def trial_primes(bound: int) -> list[int]:
    """List primes through the inclusive upper bound by trial division."""
    return [
        p for p in range(2, bound + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


################################################################
# Only the first sieve hit for a composite gives its smallest prime factor.
def sieve_spf(bound: int) -> list[int]:
    """Build a table of smallest prime factors through the bound."""
    spf = list(range(bound + 1))
    if bound >= 1:
        spf[1] = 1
    for p in range(2, isqrt(bound) + 1):
        if spf[p] == p:
            for multiple in range(p * p, bound + 1, p):
                if spf[multiple] == multiple:
                    spf[multiple] = p
    return spf


################################################################
def factor_spf(value: int, spf: list[int]) -> dict[int, int]:
    """Factor a positive integer using the smallest-prime-factor table."""
    result: dict[int, int] = {}
    while value > 1:
        p = spf[value]
        result[p] = result.get(p, 0) + 1
        value //= p
    return result


################################################################
def factor_trial(value: int, primes: list[int]) -> tuple[dict[int, int], int]:
    """Return exponents of the listed primes and the remaining cofactor."""
    result: dict[int, int] = {}
    for p in primes:
        while value % p == 0:
            result[p] = result.get(p, 0) + 1
            value //= p
    return result, value


################################################################
def factorial_depth(n: int, p: int) -> int:
    """Compute the exponent of p in n! by floor summation."""
    exponent = 0
    remaining = n
    while remaining:
        remaining //= p
        exponent += remaining
    return exponent - (2 if p == 2 else 0)


################################################################
def valuation(value: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    assert value > 0
    exponent = 0
    while value % p == 0:
        exponent += 1
        value //= p
    return exponent


################################################################
def digest(rows: list[tuple[int, ...]]) -> str:
    """Hash the ASCII rows in order with a trailing newline per row."""
    data = "".join(",".join(map(str, row)) + "\n" for row in rows)
    return hashlib.sha256(data.encode("ascii")).hexdigest()


################################################################
# Keep both enumerations local to the same bounds for direct row comparison.
def bounded_census(first: int, last: int, height: int) -> dict[str, object]:
    """Compare two finite enumerations of adjacent smooth pairs."""
    # Route A: factor every integer with an SPF sieve, scan all adjacent pairs,
    # and obtain factorial valuations by the Legendre floor sum.
    spf = sieve_spf(height)
    factorizations = [factor_spf(x, spf) for x in range(1, height + 1)]
    rows_a: list[tuple[int, ...]] = []
    for n in range(first, last + 1):
        for lower in range(1, height):
            fa = factorizations[lower - 1]
            fb = factorizations[lower]
            if max(fa, default=1) > n or max(fb, default=1) > n:
                continue
            for x, y, fx, fy in [
                (lower, lower + 1, fa, fb),
                (lower + 1, lower, fb, fa),
            ]:
                for p, exponent in fx.items():
                    depth = factorial_depth(n, p)
                    if exponent >= depth:
                        rows_a.append((n, x, y, p, depth, exponent, len(fy)))

    # Route B: generate smooth numbers multiplicatively, detect adjacency by
    # set membership, trial-divide each selected number, and measure depths
    # directly in the exact integer n!/4. No SPF table or Legendre sum is used.
    rows_b: list[tuple[int, ...]] = []
    for n in range(first, last + 1):
        primes = trial_primes(n)
        smooth = {1}
        for p in primes:
            old = tuple(smooth)
            power = p
            while power <= height:
                smooth.update(x * power for x in old if x * power <= height)
                power *= p
        depths = {p: valuation(factorial(n) // 4, p) for p in primes}
        for lower in smooth:
            if lower + 1 not in smooth:
                continue
            for x, y in [(lower, lower + 1), (lower + 1, lower)]:
                fx, rx = factor_trial(x, primes)
                fy, ry = factor_trial(y, primes)
                assert rx == ry == 1
                for p, exponent in fx.items():
                    if exponent >= depths[p]:
                        rows_b.append((n, x, y, p, depths[p], exponent, len(fy)))
    rows_a.sort()
    rows_b.sort()
    assert rows_a == rows_b, "Independent bounded-height censuses disagree"
    assert len(set(rows_a)) == len(rows_a)
    # Y=1 is an actual small-index exception, and division by 4 matters.
    if first <= 4 <= last and height >= 3:
        assert (4, 2, 1, 2, 1, 1, 0) in rows_a
        assert (4, 2, 3, 2, 1, 1, 1) in rows_a
        assert valuation(factorial(4), 2) == 3
    return {
        "range": {
            "first_n": first,
            "last_n": last,
            "maximum_of_both_neighbours": height,
        },
        "row_schema": ["n", "X", "Y", "p", "v_p(n!/4)", "v_p(X)", "omega(Y)"],
        "qualifying_oriented_prime_records": len(rows_a),
        "sha256_csv_records": digest(rows_a),
        "records_by_omega_Y": dict(sorted(Counter(row[6] for row in rows_a).items())),
        "Y_equals_one": [row for row in rows_a if row[6] == 0],
        "rank_one_binary_records": [
            row for row in rows_a if row[3] == 2 and row[6] == 1
        ],
        "independent_routes_equal": True,
        "scope": (
            "All consecutive positive n-smooth pairs within the "
            "displayed height; no unbounded-height claim."
        ),
    }


################################################################
# Use separate exponent bounds and factorization methods for the two routes.
def complete_binary_rank_one() -> dict[str, object]:
    """Complete low-index check, conditional on the stated exponent lemma.

    The elementary proof gives r<2*C(n)<=2*n*n, where
    C(n)=2+sum_{odd p<=n}(p-1). Route A uses the sharper bound and trial
    factor removal; route B uses the looser bound and a primorial-power test.
    """
    rows_a: list[tuple[int, ...]] = []
    rows_b: list[tuple[int, ...]] = []
    checked_a = checked_b = 0
    by_n: dict[int, list[tuple[int, ...]]] = {}
    for n in range(4, 24):
        primes_a = trial_primes(n)
        depth_a = factorial_depth(n, 2)
        c_n = 2 + sum(p - 1 for p in primes_a if p > 2)
        assert c_n <= n * n
        for q in primes_a:
            if q == 2:
                continue
            for r in range(1, 2 * c_n):
                y = q**r
                for sign in (-1, 1):
                    checked_a += 1
                    x = y + sign
                    if valuation(x, 2) < depth_a:
                        continue
                    _, remainder = factor_trial(x, primes_a)
                    if remainder == 1:
                        rows_a.append((n, x, y, q, r))

        spf = sieve_spf(n)
        primes_b = [p for p in range(2, n + 1) if spf[p] == p]
        prime_product = prod(primes_b)
        depth_b = valuation(factorial(n) // 4, 2)
        modulus = 1 << depth_b
        for q in primes_b:
            if q == 2:
                continue
            for r in range(1, 2 * n * n):
                residue = pow(q, r, modulus)
                for sign in (-1, 1):
                    checked_b += 1
                    if (residue + sign) % modulus:
                        continue
                    y = q**r
                    x = y + sign
                    if pow(prime_product, x.bit_length(), x) == 0:
                        rows_b.append((n, x, y, q, r))
    rows_a.sort()
    rows_b.sort()
    assert rows_a == rows_b, "Independent complete rank-one checks disagree"
    assert all(row[0] < 10 for row in rows_a)
    assert [row for row in rows_a if row[0] in (8, 9)] == [
        (8, 2400, 2401, 7, 4),
        (9, 2400, 2401, 7, 4),
    ]
    for n in range(4, 24):
        by_n[n] = [row for row in rows_a if row[0] == n]

    # Exact anchors for the analytic n>=24 tail: the ratio of n^4 over
    # (n+2)^4 is controlled by (13/12)^4<2, and the prescribed binary
    # depth increases by at least one in each step of length two.
    tail_anchors = []
    for n in (24, 25):
        left = 1 << factorial_depth(n, 2)
        right = 2 * n**4
        assert left >= right
        tail_anchors.append({"n": n, "2^depth": left, "2*n^4": right})
    assert 13**4 < 2 * 12**4
    return {
        "range": {"first_n": 4, "last_n": 23, "height_bound": None},
        "coverage_lemma": (
            "For Y=q^r and n-smooth X=Y+/-1, r<2*C(n)<=2*n^2; see proof note."
        ),
        "route_A_signed_cases": checked_a,
        "route_B_signed_cases": checked_b,
        "row_schema": ["n", "X", "Y", "q", "r"],
        "qualifying_records": len(rows_a),
        "sha256_csv_records": digest(rows_a),
        "records_by_n": by_n,
        "independent_routes_equal": True,
        "tail_anchor_checks": tail_anchors,
        "tail_ratio_integer_check": {"13^4": 13**4, "2*12^4": 2 * 12**4},
        "scope": (
            "Finite low-index computation plus exact anchors for a "
            "separately proved induction. No machine-checked proof is "
            "asserted."
        ),
    }


################################################################
def fermat_controls() -> dict[str, object]:
    """Check the selected Fermat number factorizations."""
    rows = []
    for j, expected in [
        (2, {17: 1}),
        (3, {257: 1}),
        (4, {65537: 1}),
        (5, {641: 1, 6700417: 1}),
    ]:
        y = 1 << (1 << j)
        x = y + 1
        for p in expected:
            assert p >= 2
            assert all(p % d for d in range(2, isqrt(p) + 1))
        assert prod(p**e for p, e in expected.items()) == x
        n = p = max(expected)
        assert factorial_depth(n, p) == 1 <= expected[p]
        rows.append(
            {
                "j": j,
                "n": n,
                "p": p,
                "X": x,
                "Y": y,
                "factorization_X": expected,
                "omega_Y": 1,
            }
        )
    return {
        "examples": rows,
        "family_argument": (
            "For every j>=2 take p=P^+(2^(2^j)+1), n=p, X=2^(2^j)+1, "
            "Y=2^(2^j). Fermat numbers are pairwise coprime, so these "
            "give unbounded distinct n with k=1. Factorization of all "
            "Fermat numbers is not required by the argument."
        ),
        "limitation": (
            "Refutes removing all restrictions on p; does not establish "
            "sharpness of alpha=1/2."
        ),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print bounded, binary and Fermat controls as JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=4)
    parser.add_argument("--last", type=int, default=40)
    parser.add_argument("--height", type=int, default=20000)
    args = parser.parse_args()
    assert 4 <= args.first <= args.last
    assert args.height >= 2
    report = {
        "bounded_height_census": bounded_census(args.first, args.last, args.height),
        "complete_binary_rank_one": complete_binary_rank_one(),
        "large_moving_prime_counterfamily": fermat_controls(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
