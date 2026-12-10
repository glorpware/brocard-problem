"""Check signed shifts in the finite window below the A10 scalar cutoff.

Let W^2 = m + c. For 2 <= |c| <= 262143 a prime q dividing n! obstructs
this shift if both c-1 and c+1 are nonsquares modulo q.  A positive c with
either neighbour an integer square passes that test at every prime.

Method A uses integer square roots, trial primality and Euler's criterion.
Method B builds the exceptional set from square neighbours, sieves primes
and enumerates polynomial roots via the sets of W^2 +- 1 modulo each q.
The two sorted complete tables must be identical.  Neither method silently
classifies an exhausted search as an exception.

For rows with q > max(32, |c|+1), enumerate every residue modulo a prime
power dividing max(32, |c|+1)! and verify that (W^2-c)^2 - 1 never vanishes.
The report stores every exceptional row of this kind, plus the larger list
with q > |c|+1.  The complete sorted tables are represented by SHA-256.
For 8 <= n <= 31, test the actual factorial target modulo prime powers
supported on primes through n.  Some of these moduli do not divide n!.
All checks are finite.  No assumption about GRH is used by this program.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import factorial, isqrt
from pathlib import Path
from typing import Any

LIMIT = 262143
SEARCH_BOUND = 512
MIN_N = 32
MODULI = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 9, 16, 25, 27, 32, 49)


def require(condition: bool, message: str) -> None:
    """Keep certificate checks active even under python -O."""
    if not condition:
        raise ValueError(message)


def trial_prime(number: int) -> bool:
    """Test each candidate by direct trial division."""
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def euler_scan() -> dict[int, int | None]:
    """Determine every least witness by trial primality and modular powers."""
    primes = [p for p in range(3, SEARCH_BOUND + 1, 2) if trial_prime(p)]
    rows: dict[int, int | None] = {}
    for c in range(-LIMIT, LIMIT + 1):
        if abs(c) < 2:
            continue
        if c > 0 and (isqrt(c - 1) ** 2 == c - 1 or isqrt(c + 1) ** 2 == c + 1):
            rows[c] = None
            continue
        for q in primes:
            exponent = (q - 1) // 2
            if pow(c - 1, exponent, q) == q - 1 and pow(c + 1, exponent, q) == q - 1:
                rows[c] = q
                break
        else:
            raise ValueError(f"Euler scan exhausted at c={c}")
    return rows


def polynomial_scan() -> dict[int, int | None]:
    """Sieve primes, generate exceptions, and check W^2 +- 1 residue sets."""
    exceptions = set()
    u = 1
    while u * u <= LIMIT + 1:
        for c in (u * u - 1, u * u + 1):
            if 2 <= c <= LIMIT:
                exceptions.add(c)
        u += 1

    possible = [True] * (SEARCH_BOUND + 1)
    polynomial_images: dict[int, set[int]] = {}
    for q in range(2, SEARCH_BOUND + 1):
        if not possible[q]:
            continue
        for multiple in range(q * 2, SEARCH_BOUND + 1, q):
            possible[multiple] = False
        if q != 2:
            polynomial_images[q] = {
                (w * w + sign) % q for w in range(q) for sign in (-1, 1)
            }

    rows: dict[int, int | None] = {}
    for s in range(2, LIMIT + 1):
        for c in (s, -s):
            if c in exceptions:
                rows[c] = None
                continue
            for q, image in polynomial_images.items():
                if c % q not in image:
                    rows[c] = q
                    break
            else:
                raise ValueError(f"polynomial scan exhausted at c={c}")
    return rows


def prime_power(modulus: int) -> tuple[int, int] | None:
    """Return the prime and exponent for a prime power of exponent at least 2."""
    for p in range(2, isqrt(modulus) + 1):
        if modulus % p == 0:
            # The least divisor is automatically prime.
            exponent, rest = 0, modulus
            while rest % p == 0:
                exponent += 1
                rest //= p
            if rest == 1:
                return p, exponent
            break
    return None


def power_certificate(c: int, q: int) -> dict[str, int]:
    """Find the smallest obstructing prime power and check its factorial margin."""
    n = max(MIN_N, abs(c) + 1)
    require(q > n, "prime-power search requested for a prime-covered row")
    product = factorial(n)
    for modulus in range(4, SEARCH_BOUND + 1):
        data = prime_power(modulus)
        if data is None or product % modulus:
            continue
        p, exponent = data
        if any(((w * w - c) ** 2 - 1) % modulus == 0 for w in range(modulus)):
            continue
        # Recheck the actual shifted polynomial and the Legendre factorial
        # valuation, using direct divisibility for the first calculation.
        require(trial_prime(p) and p**exponent == modulus, "bad prime power")
        require(
            check_small_modulus(n, c, modulus),
            f"unexpected factorial root for c={c}",
        )
        valuation, multiple = 0, p
        while multiple <= n:
            valuation += n // multiple
            multiple *= p
        require(valuation >= exponent, "inconsistent factorial divisibility")
        return {
            "c": c,
            "least_odd_prime": q,
            "minimum_n": n,
            "prime": p,
            "exponent": exponent,
            "modulus": modulus,
            "factorial_valuation": valuation,
            "factorial_remainder": product % modulus,
            "quartic_root_count": 0,
        }
    raise ValueError(f"no verified prime-power obstruction for c={c}")


def row_hash(rows: dict[int, int | None]) -> str:
    """Hash sorted ASCII c,q lines, with '-' for a square-neighbour exception."""
    digest = hashlib.sha256()
    for c, q in sorted(rows.items()):
        digest.update(f"{c},{'-' if q is None else q}\n".encode("ascii"))
    return digest.hexdigest()


def check_small_modulus(n: int, c: int, modulus: int) -> bool:
    """Check an actual factorial target both directly and via root sets."""
    target = factorial(n) + 1
    direct = any(((w * w - c) ** 2 - target) % modulus == 0 for w in range(modulus))
    # Compute n! recursively modulo the modulus, without taking factorial.
    value = 1
    for j in range(2, n + 1):
        value = value * j % modulus
    roots = {m for m in range(modulus) if m * m % modulus == (value + 1) % modulus}
    squares = {pow(w, 2, modulus) for w in range(modulus)}
    intersection = any((m + c) % modulus in squares for m in roots)
    require(direct == intersection, f"root tests disagree at {(n, c, modulus)}")
    return not direct


def small_windows(rows: dict[int, int | None]) -> dict[str, Any]:
    """Certify 8..31 by actual quartics over all listed available prime powers."""
    digest = hashlib.sha256()
    total = 0
    skipped = 0
    controls = []
    histogram: dict[int, int] = {}
    for n in range(8, MIN_N):
        for c in range(1 - n, n):
            if abs(c) < 2:
                continue
            if rows[c] is None:
                skipped += 1
                continue
            failing = []
            for modulus in MODULI:
                factors = prime_power(modulus)
                p, exponent = factors if factors is not None else (modulus, 1)
                require(trial_prime(p) and p**exponent == modulus, "invalid modulus")
                if p <= n and check_small_modulus(n, c, modulus):
                    failing.append(modulus)
            require(bool(failing), f"small-window case unresolved at {(n, c)}")
            first = failing[0]
            digest.update(f"{n},{c},{first}\n".encode("ascii"))
            histogram[first] = histogram.get(first, 0) + 1
            total += 1
            if n in (8, 9) and c == -6:
                require(25 in failing, f"missing modulus 25 at n={n}")
                controls.append(
                    {
                        "n": n,
                        "c": c,
                        "failing_moduli": failing,
                        "factorial_remainder_mod_25": factorial(n) % 25,
                    }
                )
    require(check_small_modulus(7, 3, 32), "n=7, c=3 boundary control failed")
    return {
        "n_inclusive": [8, MIN_N - 1],
        "abs_c_range": "2 <= |c| < n",
        "tested_moduli_in_order_when_prime_base_at_most_n": list(MODULI),
        "direct_quartic_and_root_set_intersection_agree": True,
        "nonexceptional_pairs_obstructed": total,
        "positive_square_neighbour_pairs_skipped": skipped,
        "unresolved_nonexceptional_pairs": 0,
        "first_failing_modulus_counts": dict(sorted(histogram.items())),
        "row_format": "ASCII n,c,first_failing_modulus with LF, increasing n then c",
        "rows_sha256": digest.hexdigest(),
        "actual_factorial_controls": controls,
        "boundary_control": {
            "n": 7,
            "c": 3,
            "modulus": 32,
            "factorial_plus_one_remainder": (factorial(7) + 1) % 32,
            "quartic_root_count": 0,
        },
    }


def summarize(rows: dict[int, int | None]) -> dict[str, Any]:
    """Record extrema and every row outside its own prime window."""
    witnessed = {c: q for c, q in rows.items() if q is not None}
    maximum = max(witnessed.values())
    outside = [[c, q] for c, q in sorted(witnessed.items()) if q > abs(c) + 1]
    threshold = max(q for c, q in outside)
    return {
        "signed_shifts": len(rows),
        "square_neighbour_exceptions": len(rows) - len(witnessed),
        "shifts_with_prime_witness": len(witnessed),
        "all_rows_sha256": row_hash(rows),
        "maximum_least_prime": maximum,
        "maximum_attained_at": sorted(c for c, q in witnessed.items() if q == maximum),
        "least_prime_above_abs_c_plus_one": outside,
        "uniform_prime_threshold_in_scanned_range": threshold,
        "threshold_attained_at": [c for c, q in outside if q == threshold],
    }


def report() -> dict[str, Any]:
    """Compare both full scans and check residual prime-power certificates."""
    euler = euler_scan()
    polynomial = polynomial_scan()
    require(len(euler) == 2 * (LIMIT - 1), "missing shifts")
    require(euler == polynomial, "the two complete signed-shift scans disagree")
    del polynomial
    negative = {c: q for c, q in euler.items() if c < 0}
    positive = {c: q for c, q in euler.items() if c > 0}
    powers = [
        power_certificate(c, q)
        for c, q in sorted(euler.items())
        if q is not None and q > max(MIN_N, abs(c) + 1)
    ]
    return {
        "schema": "A10-signed-window-local-certificates-v1",
        "shift_convention": "W^2 = m+c, with n!+1 = m^2",
        "abs_c_inclusive": [2, LIMIT],
        "minimum_n": MIN_N,
        "search_bound_inclusive": SEARCH_BOUND,
        "method_a": "integer square roots, trial primality, Euler criterion",
        "method_b": "generated square neighbours, sieve, W^2 +- 1 images",
        "comparison": "all signed shifts agree on exceptions and least odd prime",
        "row_format": "ASCII c,q with LF, increasing c, '-' for square neighbours",
        "all_rows_sha256": row_hash(euler),
        "negative": summarize(negative),
        "positive": summarize(positive),
        "prime_power_certificates": powers,
        "unresolved_nonexceptional_shifts": [],
        "small_windows": small_windows(euler),
    }


def main() -> int:
    """Write the compact deterministic signed-shift report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path("docs/data/A10-signed-windows.json")
    )
    args = parser.parse_args()
    data = json.dumps(report(), indent=2) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(data, encoding="utf-8")
    print(data, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
