"""Exact checks for the factorial prime-prefix mass threshold.

Method A: sieve, floor-sum valuations, factorial, direct squared comparison.
Method B: trial primes, digit-sum valuations, balanced product, complementary
factor comparison. The finite threshold is necessary, not a certificate of
arbitrary-prefix extension at a specified microscopic width.
"""

# --- Imports --- #
import argparse
import json
from math import factorial, isqrt
from pathlib import Path

# --- Helpers --- #


################################################################
def sieve(n: int) -> list[int]:
    """List primes through n using the sieve of Eratosthenes."""
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\0" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


################################################################
def floors(n: int, p: int) -> int:
    """Compute the exponent of p in n!/4 by summing floor quotients."""
    e = 0
    while n:
        n //= p
        e += n
    return e - 2 * (p == 2)


################################################################
def trial_primes(n: int) -> list[int]:
    """Generate primes through n by division by previously found primes."""
    primes: list[int] = []
    for candidate in range(2, n + 1):
        for p in primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                break
        else:
            primes.append(candidate)
            continue
        if p * p > candidate:
            primes.append(candidate)
    return primes


################################################################
def digits(n: int, p: int) -> int:
    """Compute the exponent of p in n!/4 from the base-p digit sum."""
    q, s = n, 0
    while q:
        q, d = divmod(q, p)
        s += d
    return (n - s) // (p - 1) - 2 * (p == 2)


################################################################
def product_tree(values: list[int]) -> int:
    """Multiply the integers with a balanced tree of pairwise products."""
    while len(values) > 1:
        values = [values[i] * values[i + 1] for i in range(0, len(values) - 1, 2)] + (
            values[-1:] if len(values) % 2 else []
        )
    return values[0] if values else 1


################################################################
def method_a(n: int) -> tuple[int, int, int]:
    """Find where the squared prefix first exceeds n!/4."""
    total = factorial(n) // 4
    prefix, last = 1, 1
    for p in sieve(n):
        candidate = prefix * p ** floors(n, p)
        if candidate * candidate > total:
            return last, p, total
        prefix, last = candidate, p
    raise ArithmeticError("full prefix should exceed sqrt(n!/4)")


################################################################
def method_b(n: int) -> tuple[int, int, int]:
    """Find where the prefix first exceeds its remaining complement."""
    primes = trial_primes(n)
    blocks = [p ** digits(n, p) for p in primes]
    total = product_tree(blocks)
    prefix, remaining, last = 1, total, 1
    for p, block in zip(primes, blocks, strict=True):
        prefix *= block
        remaining, remainder = divmod(remaining, block)
        if remainder:
            raise ArithmeticError("non-exact complement division")
        if prefix > remaining:
            return last, p, total
        last = p
    raise ArithmeticError("full prefix should exceed its complement")


################################################################
def check(indices: list[int]) -> dict[str, object]:
    """Compare both threshold computations for each requested index."""
    rows = []
    for n in indices:
        a, b = method_a(n), method_b(n)
        if a != b:
            raise ArithmeticError(f"methods disagree at {n}")
        last, first, _ = a
        rows.append(
            {"n": n, "last_non_overweight_prime": last, "first_overweight_prime": first}
        )
    return {
        "schema": "i4-prefix-mass-threshold-v1",
        "rows": rows,
        "methods": [
            "factorial/sieve/Legendre floors/square comparison",
            "trial primes/digit sums/product tree/complement comparison",
        ],
        "scope": "exact finite mass threshold only",
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the checked prefix thresholds for the requested indices."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--indices",
        nargs="+",
        type=int,
        default=[
            4,
            5,
            7,
            10,
            20,
            50,
            64,
            100,
            200,
            500,
            1000,
            2000,
            5000,
            10000,
            20000,
            50000,
            100000,
            200000,
        ],
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(args.indices) < 4:
        parser.error("n must be >= 4")
    result = check(args.indices)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
