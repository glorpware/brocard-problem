"""Reproduce J8's rounded factorial constructions by two independent methods.

Run from the repository root::

    python3 scripts/generalized/gcd_gap_frontier.py --limit 300 \
        --extra 500 1000 2000 --output docs/computations/gcd-gap-frontier

The comparison and all arithmetic certificates use integers. Logarithmic columns
are descriptive floating-point values, not numerical tests of the abc conjecture.
The reference module independently computes factorials, valuations, roots and gcds.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from functools import cache
from pathlib import Path

from gcd_gap_reference import construction as reference_construction

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

GAMMAS = ((0, 1), (1, 4), (1, 2), (3, 4), (1, 1))
EXPONENTS = (2, 3, 4, 5, 8)
FIELDS = (
    "n",
    "k",
    "gamma_num",
    "gamma_den",
    "factorial",
    "h",
    "quotient",
    "root",
    "lower_base",
    "lower_gap",
    "lower_gcd",
    "upper_base",
    "upper_gap",
    "upper_gcd",
)


# --- Helpers --- #


################################################################
@cache
def factorial_data(n: int) -> tuple[int, tuple[tuple[int, int], ...]]:
    """Return n! and its prime valuations by a sieve and Legendre's formula."""
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
    valuations = []
    for p in range(2, n + 1):
        if flags[p]:
            exponent, power = 0, p
            while power <= n:
                exponent += n // power
                power *= p
            valuations.append((p, exponent))
    return math.factorial(n), tuple(valuations)


################################################################
def integer_root(value: int, exponent: int) -> int:
    """Return the floor of the positive kth root by descending integer Newton."""
    if value < 1 or exponent < 2:
        raise ValueError("value must be positive and exponent at least two")
    root = 1 << ((value.bit_length() + exponent - 1) // exponent)
    while True:
        next_root = (
            (exponent - 1) * root + value // root ** (exponent - 1)
        ) // exponent
        if next_root >= root:
            return root
        root = next_root


################################################################
def construction(n: int, k: int, gamma_num: int, gamma_den: int) -> dict[str, int]:
    """Construct the first powers on either side on the h-multiple lattice."""
    if any(type(value) is not int for value in (n, k, gamma_num, gamma_den)):
        raise TypeError("n, k, gamma_num, and gamma_den must be integers")
    if n < 2 or k < 2 or gamma_den <= 0 or not 0 <= gamma_num <= gamma_den:
        raise ValueError("require n,k >= 2 and 0 <= gamma_num/gamma_den <= 1")
    common = math.gcd(gamma_num, gamma_den)
    gamma_num //= common
    gamma_den //= common
    factorial, valuations = factorial_data(n)
    h = math.prod(p ** (gamma_num * v // (gamma_den * k)) for p, v in valuations)
    quotient, remainder = divmod(factorial, h**k)
    if remainder:
        raise AssertionError("the prescribed kth power must divide the factorial")
    root = integer_root(quotient, k)
    lower_base, upper_base = h * root, h * (root + 1)
    return {
        "n": n,
        "k": k,
        "gamma_num": gamma_num,
        "gamma_den": gamma_den,
        "factorial": factorial,
        "h": h,
        "quotient": quotient,
        "root": root,
        "lower_base": lower_base,
        "lower_gap": factorial - lower_base**k,
        "lower_gcd": math.gcd(factorial, lower_base**k),
        "upper_base": upper_base,
        "upper_gap": upper_base**k - factorial,
        "upper_gcd": math.gcd(factorial, upper_base**k),
    }


# --- Verification --- #


################################################################
def certify(row: dict[str, int]) -> None:
    """Check divisibility, strict brackets and both integer rounding bounds."""
    factorial, h, k = row["factorial"], row["h"], row["k"]
    quotient, root = row["quotient"], row["root"]
    assert h**k * quotient == factorial
    assert root**k < quotient < (root + 1) ** k
    assert row["lower_base"] == h * root
    assert row["upper_base"] == h * (root + 1)
    assert row["lower_base"] >= 1
    for side, constant in (("lower", k), ("upper", k * 2 ** (k - 1))):
        base, gap, divisor = (row[f"{side}_{key}"] for key in ("base", "gap", "gcd"))
        assert gap > 0
        assert abs(base**k - factorial) == gap
        assert divisor % h**k == 0
        assert factorial % divisor == 0
        assert base**k % divisor == 0
        assert gap % divisor == 0
        assert gap**k <= constant**k * h**k * factorial ** (k - 1)


################################################################
def canonical_row(row: dict[str, int]) -> bytes:
    """Serialize all exact integers in a fixed order, without decimal-size limits."""
    return ("|".join(format(row[field], "x") for field in FIELDS) + "\n").encode(
        "ascii"
    )


################################################################
def descriptive_row(row: dict[str, int], digest: str) -> dict[str, int | float | str]:
    """Return readable logarithmic diagnostics after exact verification."""
    scale = math.log(row["factorial"])
    k = row["k"]
    gamma = row["gamma_num"] / row["gamma_den"]
    result: dict[str, int | float | str] = {
        "n": row["n"],
        "k": k,
        "gamma": f"{row['gamma_num']}/{row['gamma_den']}",
        "prescribed_gcd_exponent": k * math.log(row["h"]) / scale,
        "target_gap_exponent": 1 - 1 / k + gamma / k,
    }
    for side in ("lower", "upper"):
        gcd_exponent = math.log(row[f"{side}_gcd"]) / scale
        gap_exponent = math.log(row[f"{side}_gap"]) / scale
        result[f"{side}_gcd_exponent"] = gcd_exponent
        result[f"{side}_gap_exponent"] = gap_exponent
        result[f"{side}_frontier_residual"] = gap_exponent - (
            1 - 1 / k + gcd_exponent / k
        )
        result[f"{side}_log_relative_gap"] = math.log(row[f"{side}_gap"]) - scale
    result["exact_row_sha256"] = digest
    return result


################################################################
def exhaustive_root_check() -> int:
    """Compare Newton against direct enumeration on a small, complete domain."""
    checked = 0
    for k in range(2, 13):
        expected = 1
        for value in range(1, 4097):
            while (expected + 1) ** k <= value:
                expected += 1
            assert integer_root(value, k) == expected
            checked += 1
    return checked


# --- Computation --- #


################################################################
def run(indices: list[int], output: Path) -> dict[str, object]:
    """Compare independent methods, certify exact identities, and write evidence."""
    output.mkdir(parents=True, exist_ok=True)
    root_checks = exhaustive_root_check()
    digest = hashlib.sha256()
    rows = []
    for n in indices:
        for k in EXPONENTS:
            for numerator, denominator in GAMMAS:
                primary = construction(n, k, numerator, denominator)
                reference = reference_construction(n, k, numerator, denominator)
                if primary != reference:
                    parameters = (n, k, numerator, denominator)
                    raise AssertionError(f"independent mismatch: {parameters}")
                certify(primary)
                encoded = canonical_row(primary)
                digest.update(encoded)
                rows.append(
                    descriptive_row(primary, hashlib.sha256(encoded).hexdigest())
                )
    with (output / "profiles.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary: dict[str, object] = {
        "claim": "J8.7",
        "indices": indices,
        "exponents": list(EXPONENTS),
        "gammas": [f"{p}/{q}" for p, q in GAMMAS],
        "constructions_compared": len(rows),
        "signed_gaps_checked": 2 * len(rows),
        "root_cases_checked_by_exhaustion": root_checks,
        "exact_stream_sha256": digest.hexdigest(),
        "serialization": (
            "FIELDS order; each nonnegative integer lowercase hex; pipe-separated; LF"
        ),
        "fields": list(FIELDS),
        "method_a": (
            "stdlib factorial, Eratosthenes sieve, Legendre valuations, "
            "integer Newton root, math.gcd"
        ),
        "method_b": (
            "iterated product, trial-factorization of each factor, "
            "binary-search root, Euclidean gcd"
        ),
        "integer_certificates": [
            "h^k divides n!",
            "t^k < n!/h^k < (t+1)^k",
            "positive signed gaps and gcd divisible by h^k",
            "gcd divides both endpoints and their difference",
            "D_minus^k <= k^k h^k (n!)^(k-1)",
            "D_plus^k <= (k*2^(k-1))^k h^k (n!)^(k-1)",
        ],
        "scope": (
            "finite arithmetic only; neither abc nor asymptotic limits "
            "are computationally certified"
        ),
        "diagnostic_precision": (
            "Python math.log; CSV logarithms are approximate "
            "and not acceptance conditions"
        ),
    }
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


# --- Entry point --- #


################################################################
def main() -> int:
    """Parse a reproducible finite range and print the compact exact result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=300)
    parser.add_argument("--extra", type=int, nargs="*", default=[500, 1000, 2000])
    parser.add_argument(
        "--output", type=Path, default=Path("docs/computations/gcd-gap-frontier")
    )
    args = parser.parse_args()
    indices = sorted(set(range(2, args.limit + 1)) | set(args.extra))
    if not indices or min(indices) < 2:
        parser.error("all indices must be at least two")
    summary = run(indices, args.output)
    for key in (
        "constructions_compared",
        "signed_gaps_checked",
        "root_cases_checked_by_exhaustion",
        "exact_stream_sha256",
    ):
        print(f"{key}: {summary[key]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
