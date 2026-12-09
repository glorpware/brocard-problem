"""Numerical observations on dyadic factorial parity profiles (A11.3, A11.19, A11.22).

Two finite experiments, neither of which proves an asymptotic statement:

1. Block-mass shares. For each parity profile of n!, (2n)!, ..., the share of log(n!)
   carried by the complete prime-power blocks of its primes. A11.3 says every share
   tends to 2^(-s); the table shows how slowly. Logarithms are floating point: the
   shares are diagnostics of a limit, not yes-or-no results.
2. Lower-band coverage. For every n up to a limit and every s admissible for A11.19
   with the Baker-Harman-Pintz exponent (2^78 * 2^(40s) <= n^19), whether each of the
   2^s quotient cells in (n/4, n/2] holds a prime. This is the computation of claim
   A11.22: exact integer arithmetic, done by two methods: prime-count differences at
   the cell endpoints for every admissible s, and a walk over the primes of the band at
   the largest admissible s.

Run from the repository root:

    PYTHONPATH=src python scripts/arithmetic/dyadic_profile_observations.py
"""

# --- Imports --- #
import argparse
import bisect
import json
import math
from typing import Any

from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #

# -- Defaults of the two experiments -- #
DEFAULT_SHARE_INDICES = (10_000, 100_000, 2_000_000)
DEFAULT_SHARE_SCALES = (1, 2, 3, 5)
DEFAULT_COVERAGE_LIMIT = 60_000

# -- Integer form of the A11.19 range, 2^78 * q^40 <= n^19 with q = 2^s -- #
RANGE_TWO_EXPONENT = 78
RANGE_Q_EXPONENT = 40
RANGE_N_EXPONENT = 19

# -- Output -- #
SHARE_DECIMALS = 4

# --- Block-mass shares --- #


################################################################
def profile_code(n: int, scales: int, prime: int) -> int:
    """Return the parity profile of a prime, with n! as the most significant bit."""
    code = 0
    for exponent in range(scales):
        parity = factorial_valuation(n << exponent, prime) % 2
        code = (code << 1) | parity
    return code


################################################################
def block_valuations(n: int, scales: int) -> list[list[tuple[int, int]]]:
    """Group the pairs (p, v_p(n!)) for primes p <= n by parity profile. Exact."""
    groups: list[list[tuple[int, int]]] = [[] for _ in range(1 << scales)]
    for prime in primes_up_to(n):
        groups[profile_code(n, scales, prime)].append(
            (prime, factorial_valuation(n, prime))
        )
    return groups


################################################################
def block_shares(n: int, scales: int) -> list[float]:
    """Return each profile's share of log(n!), as floating-point diagnostics."""
    masses = []
    for group in block_valuations(n, scales):
        terms = [valuation * math.log(prime) for prime, valuation in group]
        masses.append(math.fsum(terms))
    total = math.fsum(masses)
    return [mass / total for mass in masses]


# --- Lower-band coverage --- #


################################################################
def is_admissible(n: int, scales: int) -> bool:
    """Return whether 2^s lies in the A11.19 range for the exponent 21/40."""
    left = 1 << (RANGE_TWO_EXPONENT + RANGE_Q_EXPONENT * scales)
    right: int = n**RANGE_N_EXPONENT
    return left <= right


################################################################
def prime_counts(limit: int) -> list[int]:
    """Return the table of pi(x) for 0 <= x <= limit."""
    counts = [0] * (limit + 1)
    for prime in primes_up_to(limit):
        counts[prime] = 1
    for value in range(1, limit + 1):
        counts[value] += counts[value - 1]
    return counts


################################################################
def missing_cells_by_counts(n: int, scales: int, counts: list[int]) -> int:
    """Count the quotient cells (T/(k+1), T/k], q <= k < 2q, that hold no prime.

    Here q = 2^s and T = q*n/2. An integer p lies in the cell exactly when
    floor(T/(k+1)) < p <= floor(T/k), so two values of pi decide each cell.
    """
    modulus = 1 << scales
    largest_index = (modulus * n) // 2
    missing = 0
    for quotient in range(modulus, 2 * modulus):
        upper = largest_index // quotient
        lower = largest_index // (quotient + 1)
        if counts[upper] == counts[lower]:
            missing += 1
    return missing


################################################################
def missing_cells_by_primes(n: int, scales: int, primes: list[int]) -> int:
    """Count the empty cells by reading floor(T/p) for each prime p in (n/4, n/2]."""
    modulus = 1 << scales
    largest_index = (modulus * n) // 2
    first = bisect.bisect_right(primes, n // 4)
    last = bisect.bisect_right(primes, n // 2)
    seen = set()
    for prime in primes[first:last]:
        seen.add(largest_index // prime)
    return modulus - len(seen)


################################################################
def coverage_summary(limit: int) -> dict[str, Any]:
    """Test every admissible pair (n, s) with n <= limit by both methods.

    A cell at scale s is the union of two cells at scale s + 1, so the prime walk
    is made only at the largest admissible s of each n; an empty cell at a smaller
    s would force an empty cell there.
    """
    primes = primes_up_to(limit)
    counts = prime_counts(limit)
    pairs = 0
    largest_modulus = 0
    failures: list[tuple[int, int, int]] = []
    walk_failures: list[tuple[int, int, int]] = []
    square_failures: list[tuple[int, int]] = []
    for n in range(4, limit + 1):
        scales = 1
        while is_admissible(n, scales):
            pairs += 1
            largest_modulus = max(largest_modulus, 1 << scales)
            missing = missing_cells_by_counts(n, scales, counts)
            if missing:
                failures.append((n, scales, missing))
            # Every prime of the band exceeds n/4; A11.19 needs p^2 > T = 2^(s-1) n.
            if (n // 4 + 1) ** 2 <= n << (scales - 1):
                square_failures.append((n, scales))
            scales += 1
        if scales > 1:
            missing = missing_cells_by_primes(n, scales - 1, primes)
            if missing:
                walk_failures.append((n, scales - 1, missing))
    return {
        "n_max": limit,
        "admissible_pairs": pairs,
        "largest_modulus": largest_modulus,
        "pairs_with_empty_cell_by_counts": failures,
        "largest_scale_pairs_with_empty_cell_by_primes": walk_failures,
        "pairs_with_prime_square_not_above_T": square_failures,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print both experiments as one JSON document."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--share-indices", type=int, nargs="*", default=list(DEFAULT_SHARE_INDICES)
    )
    parser.add_argument("--coverage-limit", type=int, default=DEFAULT_COVERAGE_LIMIT)
    arguments = parser.parse_args()
    if any(n < 2 for n in arguments.share_indices) or arguments.coverage_limit < 4:
        parser.error("share indices must be at least 2 and the coverage limit 4")
    shares = []
    for n in arguments.share_indices:
        for scales in DEFAULT_SHARE_SCALES:
            values = block_shares(n, scales)
            shares.append(
                {
                    "n": n,
                    "scales": scales,
                    "target": round(1 / (1 << scales), SHARE_DECIMALS),
                    "least_share": round(min(values), SHARE_DECIMALS),
                    "largest_share": round(max(values), SHARE_DECIMALS),
                }
            )
    result = {
        "block_mass_shares": shares,
        "lower_band_coverage": coverage_summary(arguments.coverage_limit),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
