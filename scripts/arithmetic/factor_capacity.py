"""Compare two exact support-capacity bounds for consecutive factors of n!/4.

A Brown pair gives a(a+1)=n!/4. Each factor uses complete prime-power blocks
and is at least floor(sqrt(n!/4)). The first method sorts the blocks obtained
by Legendre's formula. The independent method factors every integer up to n,
uses cardinality dynamic programming, and compares integer squares without
computing a square root. These bounds are necessary conditions only.
"""

import argparse
import json
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path
from typing import TypedDict

DEFAULT_INDICES = (4, 5, 6, 7, 8, 12, 15, 23, 50, 100, 500, 1000, 10_000)
BASE_COMMIT = "560e24a4f789da5a76ce2b73696b039e8d1effcf"


class CapacityRow(TypedDict):
    """Necessary minimum support sizes for one factorial index."""

    n: int
    available_primes: int
    each_factor_min_prime_count: int | None
    even_factor_min_prime_count: int | None
    odd_factor_min_prime_count: int | None
    excluded_by_support_counts_alone: bool
    target_bit_length: int


def primes_through(n: int) -> list[int]:
    """Generate primes at most n by the sieve of Eratosthenes."""
    flags = bytearray([1]) * (n + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def exponent(n: int, p: int) -> int:
    """Return the exponent of the prime p in n! by Legendre's formula."""
    result = 0
    while n:
        n //= p
        result += n
    return result


def required_count(
    blocks: list[int], target: int, initial: int = 1, initial_count: int = 0
) -> int | None:
    """Return the minimum capacity count, choosing the largest available blocks."""
    running = initial
    count = initial_count
    if running >= target:
        return count
    for block in sorted(blocks, reverse=True):
        running *= block
        count += 1
        if running >= target:
            return count
    return None


def analyze_legendre(n: int) -> CapacityRow:
    """Compute the support bounds by prime-power sizes and an integer square root."""
    if n < 4:
        raise ValueError("the factorial index must be at least 4")
    primes = primes_through(n)
    blocks = [p ** (exponent(n, p) - (2 if p == 2 else 0)) for p in primes]
    total = factorial(n) // 4
    if prod(blocks) != total:
        raise ValueError(f"the Legendre blocks do not reconstruct n!/4 at n={n}")
    target = isqrt(total)
    each = required_count(blocks, target)
    even = required_count(blocks[1:], target, blocks[0], 1)
    odd = required_count(blocks[1:], target)
    excluded = even is None or odd is None or even + odd > len(primes)
    return {
        "n": n,
        "available_primes": len(primes),
        "each_factor_min_prime_count": each,
        "even_factor_min_prime_count": even,
        "odd_factor_min_prime_count": odd,
        "excluded_by_support_counts_alone": excluded,
        "target_bit_length": target.bit_length(),
    }


def trial_blocks(n: int) -> dict[int, int]:
    """Factor the integers 2 through n by trial division and remove two twos."""
    exponents: dict[int, int] = {}
    for integer in range(2, n + 1):
        remaining = integer
        divisor = 2
        while divisor * divisor <= remaining:
            while remaining % divisor == 0:
                exponents[divisor] = exponents.get(divisor, 0) + 1
                remaining //= divisor
            divisor += 1
        if remaining > 1:
            exponents[remaining] = exponents.get(remaining, 0) + 1
    exponents[2] -= 2
    return {p: p**power for p, power in exponents.items()}


def dynamic_count(
    blocks: list[int], total: int, initial: int = 1, initial_count: int = 0
) -> int | None:
    """Find the exact capacity count by cardinality dynamic programming.

    For an integer product x, x >= floor(sqrt(total)) is equivalent to
    (x+1)^2 > total. No square root or sorting is used. Only counts through
    the current least feasible count need to be retained.
    """
    if (initial + 1) ** 2 > total:
        return initial_count
    maxima = [initial]
    for block in blocks:
        maxima.append(maxima[-1] * block)
        for count in range(len(maxima) - 2, 0, -1):
            maxima[count] = max(maxima[count], maxima[count - 1] * block)
        if (maxima[-1] + 1) ** 2 > total:
            while len(maxima) > 1 and (maxima[-2] + 1) ** 2 > total:
                maxima.pop()
    if (maxima[-1] + 1) ** 2 > total:
        return len(maxima) - 1 + initial_count
    return None


def analyze_dynamic(n: int) -> CapacityRow:
    """Compute independent bounds using trial factors and dynamic programming."""
    if n < 4:
        raise ValueError("the factorial index must be at least 4")
    blocks = trial_blocks(n)
    total = prod(range(2, n + 1)) // 4
    if prod(blocks.values()) != total:
        raise ValueError(f"the trial blocks do not reconstruct n!/4 at n={n}")
    odd_blocks = [block for prime, block in blocks.items() if prime != 2]
    each = dynamic_count(list(blocks.values()), total)
    even = dynamic_count(odd_blocks, total, blocks[2], 1)
    odd = dynamic_count(odd_blocks, total)
    excluded = even is None or odd is None or even + odd > len(blocks)
    return {
        "n": n,
        "available_primes": len(blocks),
        "each_factor_min_prime_count": each,
        "even_factor_min_prime_count": even,
        "odd_factor_min_prime_count": odd,
        "excluded_by_support_counts_alone": excluded,
        "target_bit_length": (total.bit_length() + 1) // 2,
    }


def checked_indices(indices: list[int]) -> list[int]:
    """Require a nonempty distinct list of indices at least four, then sort it."""
    if not indices:
        raise ValueError("at least one factorial index is required")
    if any(n < 4 for n in indices):
        raise ValueError("all indices must be at least 4")
    if len(set(indices)) != len(indices):
        raise ValueError("duplicate factorial indices are not permitted")
    return sorted(indices)


def survey(indices: list[int]) -> dict[str, object]:
    """Compare both methods at every requested index in increasing order."""
    indices = checked_indices(indices)
    rows = []
    for n in indices:
        first = analyze_legendre(n)
        second = analyze_dynamic(n)
        if first != second:
            raise ValueError(f"capacity methods differ at n={n}: {first}, {second}")
        rows.append(first)
    canonical = "".join(
        json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in rows
    ).encode("ascii")
    return {
        "schema_version": 1,
        "repository_base_commit": BASE_COMMIT,
        "indices": indices,
        "methods": [
            "Eratosthenes sieve, Legendre valuations, sorted blocks, "
            "integer square root",
            "trial factoring 2..n, cardinality dynamic programming, square comparison",
        ],
        "rows_sha256": sha256(canonical).hexdigest(),
        "rows": rows,
    }


def main() -> None:
    """Run both capacity computations and optionally write the verified JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indices", type=int, nargs="+", default=list(DEFAULT_INDICES))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        indices = checked_indices(args.indices)
    except ValueError as error:
        parser.error(str(error))
    result = survey(indices)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
