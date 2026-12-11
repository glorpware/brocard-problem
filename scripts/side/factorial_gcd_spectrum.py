"""Reproduce exact gcd spectra of positive solutions to m² - t² = n!.

The complete spectra through ``--full-through`` are checked three ways:
ordinary gcds of every factor pair of n!/4; a prime-exponent dynamic program;
and the primitive quotient formula. The first method factors the actual
integer n!/4 by trial division, while the latter methods use Legendre's formula.

The larger ``--small-through`` scan checks every 1 <= g <= n against the
small-gcd prime-interval table. Its factorial exponents are independently
checked by multiplying successive integers. It does not enumerate every
representation at those larger indices. All checks use exact integer arithmetic.

The quadratic scan tests all gcds through floor(n²/25), and the sharpness
scan exhibits the excluded prime-square layer at n=5p-1, g=p².

Run from any directory, for example::

    python3 scripts/side/factorial_gcd_spectrum.py --output \
        docs/computations/N4-factorial-gcd-spectrum.json
"""

# --- Imports --- #
import argparse
import hashlib
import json
from bisect import bisect_right
from collections import Counter
from collections.abc import Iterator
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from typing import Any

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def prime_sieve(limit: int) -> list[int]:
    """Return the primes at most limit by the sieve of Eratosthenes."""
    flags = bytearray(b"\1") * (limit + 1)
    if limit >= 0:
        flags[0] = 0
    if limit >= 1:
        flags[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\0" * len(range(p * p, limit + 1, p))
    return [p for p in range(2, limit + 1) if flags[p]]


################################################################
def trial_factor(value: int) -> dict[int, int]:
    """Factor a positive integer by trial division, with no prime-table input."""
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    factors: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


################################################################
def factorial_exponents(n: int) -> dict[int, int]:
    """Compute the prime exponents of n! using Legendre's floor sum."""
    result: dict[int, int] = {}
    for p in prime_sieve(n):
        quotient, exponent = n, 0
        while quotient:
            quotient //= p
            exponent += quotient
        result[p] = exponent
    return result


################################################################
def divisors(factors: dict[int, int]) -> Iterator[int]:
    """Generate all positive divisors once, with no sortedness guarantee."""
    items = list(factors.items())

    ################################################################
    def visit(index: int, value: int) -> Iterator[int]:
        if index == len(items):
            yield value
            return
        p, exponent = items[index]
        for _ in range(exponent + 1):
            yield from visit(index + 1, value)
            value *= p

    yield from visit(0, 1)


################################################################
def spectrum_by_factor_pairs(n: int) -> dict[int, int]:
    """Enumerate every u < v with uv=n!/4 and compute gcd(u+v,v-u)."""
    if n < 4:
        raise ValueError("the factorial spectrum starts at n=4")
    value = factorial(n) // 4
    factors = trial_factor(value)
    assert prod(p**e for p, e in factors.items()) == value
    counts: Counter[int] = Counter()
    for u in divisors(factors):
        v = value // u
        if u < v:
            counts[gcd(u + v, v - u)] += 1
    return dict(counts)


################################################################
def spectrum_by_valuation_dp(n: int) -> dict[int, int]:
    """Count ordered divisor allocations prime by prime, then forget order.

    For odd p the gcd exponent is min(j,e-j). At p=2, equal valuations
    give one additional factor 2 in gcd(u+v,v-u). This algorithm does not
    construct any actual factor pair or call gcd.
    """
    if n < 4:
        raise ValueError("the factorial spectrum starts at n=4")
    exponents = factorial_exponents(n)
    exponents[2] -= 2
    result = {1: 1}
    for p, exponent in exponents.items():
        local: Counter[int] = Counter()
        for j in range(exponent + 1):
            power = min(j, exponent - j)
            if p == 2 and 2 * j == exponent:
                power += 1
            local[p**power] += 1
        result = {
            old_gcd * prime_part: old_count * multiplicity
            for old_gcd, old_count in result.items()
            for prime_part, multiplicity in local.items()
        }
    assert all(count % 2 == 0 for count in result.values())
    return {g: count // 2 for g, count in result.items()}


################################################################
def quotient_count_exponent(
    exponents: dict[int, int], gcd_factors: dict[int, int]
) -> int:
    """Return log2 of the quotient-formula count, or -1 if there are no pairs.

    The input exponents must be those of a factorial n!, n>=4. For
    L=n!/g², the count is 2^(omega(L)-1) exactly when L is an integer and
    v2(L) is 0 or at least 3. The factorial is nonsquare, so L>1.
    """
    remaining_primes = len(exponents)
    for p, power in gcd_factors.items():
        residual = exponents.get(p, 0) - 2 * power
        if residual < 0:
            return -1
        if residual == 0:
            remaining_primes -= 1
    two_exponent = exponents[2] - 2 * gcd_factors.get(2, 0)
    if two_exponent in (1, 2):
        return -1
    assert remaining_primes >= 1
    return remaining_primes - 1


################################################################
def spectrum_by_quotient_formula(n: int) -> dict[int, int]:
    """Apply the primitive-quotient formula to every possible square divisor."""
    exponents = factorial_exponents(n)
    result: dict[int, int] = {}
    for g in divisors({p: e // 2 for p, e in exponents.items() if e >= 2}):
        power = quotient_count_exponent(exponents, trial_factor(g))
        if power >= 0:
            result[g] = 1 << power
    return result


################################################################
def spectrum_by_squares(n: int) -> dict[int, int]:
    """Check m²-n! directly for every possible m, for very small n only.

    Since m-t>=2 when 4 divides n!, necessarily m<=n!/4+1. This is a
    deliberately slow independent check, used only through n=10.
    """
    value = factorial(n)
    counts: Counter[int] = Counter()
    for m in range(isqrt(value) + 1, value // 4 + 2):
        square = m * m - value
        t = isqrt(square)
        if t >= 1 and t * t == square:
            counts[gcd(m, t)] += 1
    return dict(counts)


################################################################
def small_gcd_table(n: int, primes: list[int]) -> list[int]:
    """Return the N4.2 predicted count exponents for g=1,...,n.

    The table is asserted only for n>=12. Values below 12 deliberately
    retain the same rule, so its boundary failures can be recorded.
    """
    base = len(primes) - 1
    table = [base] * (n + 1)
    for p in primes:
        if 2 * p > n:
            table[p] = -1
        elif 3 * p > n:
            table[p] = table[2 * p] = base - 1
    return table


################################################################
def canonical_digest(spectra: list[tuple[int, dict[int, int]]]) -> str:
    """Hash canonical ASCII n,g,count records, sorted by n then g."""
    digest = hashlib.sha256()
    for n, counts in spectra:
        for g, count in sorted(counts.items()):
            digest.update(f"{n},{g},{count}\n".encode("ascii"))
    return digest.hexdigest()


################################################################
def verify_full_spectra(through: int) -> dict[str, Any]:
    """Compare complete distributions from three exact algorithms."""
    spectra: list[tuple[int, dict[int, int]]] = []
    summaries: list[dict[str, int]] = []
    for n in range(4, through + 1):
        factors = spectrum_by_factor_pairs(n)
        dynamic = spectrum_by_valuation_dp(n)
        formula = spectrum_by_quotient_formula(n)
        assert factors == dynamic == formula, ("full spectrum", n)
        exponents = factorial_exponents(n)
        total = (
            (exponents[2] - 1)
            * prod(e + 1 for p, e in exponents.items() if p != 2)
            // 2
        )
        assert sum(factors.values()) == total, ("total", n)
        if n <= 10:
            assert spectrum_by_squares(n) == factors, ("direct squares", n)
        spectra.append((n, factors))
        summaries.append(
            {"n": n, "representations": total, "distinct_gcds": len(factors)}
        )
    return {
        "range": [4, through],
        "methods": [
            "enumerate divisors of the actual n!/4 and compute ordinary gcds",
            "multiply local gcd-valuation distributions using Legendre exponents",
            "enumerate square divisors and apply the primitive quotient formula",
        ],
        "additional_direct_square_range": [4, min(through, 10)],
        "canonical_records": "ASCII n,g,count\\n, increasing n and g",
        "sha256": canonical_digest(spectra),
        "indices": summaries,
        "examples": {
            str(n): {str(g): count for g, count in sorted(counts.items())}
            for n, counts in spectra
            if n in (4, 7, 12)
        },
    }


################################################################
def verify_small_gcds(through: int) -> dict[str, Any]:
    """Check all g<=n, including boundary failures and exponent agreement."""
    if through < 12:
        raise ValueError("the small-gcd scan must reach n=12")
    factorizations = [trial_factor(g) for g in range(1, through + 1)]
    incremental: dict[int, int] = {}
    digest = hashlib.sha256()
    total_checks = 0
    failures: list[dict[str, Any]] = []
    selected: list[dict[str, int]] = []
    for n in range(1, through + 1):
        for p, power in factorizations[n - 1].items():
            incremental[p] = incremental.get(p, 0) + power
        if n < 4:
            continue
        direct = factorial_exponents(n)
        assert incremental == direct, ("independent factorial valuations", n)
        primes = sorted(incremental)
        table = small_gcd_table(n, primes)
        mismatches: list[dict[str, int]] = []
        exponent_counts: Counter[int] = Counter()
        for g in range(1, n + 1):
            actual = quotient_count_exponent(direct, factorizations[g - 1])
            if actual != table[g]:
                mismatches.append(
                    {"g": g, "actual_log2": actual, "table_log2": table[g]}
                )
            exponent_counts[actual] += 1
            digest.update(f"{n},{g},{actual}\n".encode("ascii"))
            total_checks += 1
        if n >= 12:
            assert not mismatches, ("small-gcd table", n, mismatches)
            pi_third = sum(3 * p <= n for p in primes)
            predicted = (n - len(primes) + pi_third) << (len(primes) - 1)
            actual_total = sum(
                multiplicity << power
                for power, multiplicity in exponent_counts.items()
                if power >= 0
            )
            assert actual_total == predicted, ("small-gcd total", n)
            if n in (12, 25, 30, 100, 1000, through):
                selected.append(
                    {
                        "n": n,
                        "prime_count": len(primes),
                        "prime_count_through_n_over_3": pi_third,
                        "gcds_with_no_representations": exponent_counts[-1],
                        "gcds_with_half_count": exponent_counts[len(primes) - 2],
                        "gcds_with_full_count": exponent_counts[len(primes) - 1],
                        "representations_with_gcd_at_most_n": actual_total,
                    }
                )
        elif mismatches:
            failures.append({"n": n, "mismatches": mismatches})
    assert [row["n"] for row in failures] == list(range(4, 12))
    return {
        "range": [4, through],
        "gcd_range": "1 <= g <= n at every index",
        "checked_pairs": total_checks,
        "methods": [
            "primitive quotient count from the exponents of n!/g^2",
            "small-gcd table from primes in (n/2,n] and (n/3,n/2]",
        ],
        "independent_exponent_checks": (
            "Legendre floor sums against accumulation of trial-factorizations "
            "of 1,...,n, at every 4<=n<=through"
        ),
        "scope": (
            "This scan compares two exact count formulas. It does not list all "
            "factor pairs at the large indices. Full enumeration is reported "
            "separately above."
        ),
        "canonical_records": "ASCII n,g,log2_count\\n; -1 denotes zero",
        "sha256": digest.hexdigest(),
        "table_failures_below_12": failures,
        "selected_indices": selected,
    }


################################################################
def verify_quadratic_gcds(through: int) -> dict[str, Any]:
    """Compare quotient counts and an independent sieve up to n²/25.

    The sieve eliminates multiples of every prime above n/2 (including
    primes above n), and halves counts at multiples of primes in (n/3,n/2].
    Its tested domain is all n=12,...,through and g=1,...,floor(n²/25).
    """
    if through < 12:
        raise ValueError("the quadratic scan must reach n=12")
    largest_gcd = through * through // 25
    primes = prime_sieve(max(largest_gcd, through))
    factorizations = [trial_factor(g) for g in range(1, largest_gcd + 1)]
    digest = hashlib.sha256()
    checked_pairs = 0
    selected: list[dict[str, int]] = []
    for n in range(12, through + 1):
        limit = n * n // 25
        exponents = factorial_exponents(n)
        base = len(exponents) - 1
        table = [base] * (limit + 1)
        first_forbidden = bisect_right(primes, n // 2)
        last = bisect_right(primes, limit)
        for p in primes[first_forbidden:last]:
            for g in range(p, limit + 1, p):
                table[g] = -1
        first_half = bisect_right(primes, n // 3)
        last_half = bisect_right(primes, min(n // 2, limit))
        for p in primes[first_half:last_half]:
            for g in range(p, limit + 1, p):
                assert table[g] == base, ("exceptional prime collision", n, g)
                table[g] -= 1
        actual_scaled_twice = 0
        for g in range(1, limit + 1):
            actual = quotient_count_exponent(exponents, factorizations[g - 1])
            assert actual == table[g], ("quadratic table", n, g, actual, table[g])
            digest.update(f"{n},{g},{actual}\n".encode("ascii"))
            checked_pairs += 1
            if actual >= 0:
                actual_scaled_twice += 1 << (actual - base + 1)
        predicted_scaled_twice = (
            2 * limit
            - 2 * sum(limit // p for p in primes[first_forbidden:last])
            - sum(limit // p for p in primes[first_half:last_half])
        )
        assert actual_scaled_twice == predicted_scaled_twice, ("quadratic total", n)
        if n in (12, 25, 100, 500, through):
            selected.append(
                {
                    "n": n,
                    "max_gcd": limit,
                    "prime_count": len(exponents),
                    "twice_count_divided_by_primitive_count": actual_scaled_twice,
                    "gcds_with_no_representations": table[1:].count(-1),
                    "gcds_with_half_count": table[1:].count(base - 1),
                    "gcds_with_full_count": table[1:].count(base),
                }
            )
    return {
        "range": [12, through],
        "gcd_range": "1 <= g <= floor(n^2/25) at every index",
        "checked_pairs": checked_pairs,
        "methods": [
            "primitive quotient formula using explicit prime exponents",
            "sieve of prime multiples from the two exceptional prime intervals",
        ],
        "scope": (
            "Exact count formulas are compared; large factor pairs are not listed."
        ),
        "canonical_records": "ASCII n,g,log2_count\\n; -1 denotes zero",
        "sha256": digest.hexdigest(),
        "selected_indices": selected,
    }


################################################################
def verify_sharpness(prime_through: int) -> dict[str, Any]:
    """Check prime-square counterexamples to extending the quadratic constant.

    For every prime p>=5, put n=5p-1 and g=p². Then vp(n!)=4, so
    the quotient count loses a prime block even though p<n/3. Consequently
    the two-layer prediction is wrong there. These witnesses lie outside
    the proved range, with g/n² tending to 1/25 from above.
    """
    primes = [p for p in prime_sieve(prime_through) if p >= 5]
    digest = hashlib.sha256()
    examples: list[dict[str, int]] = []
    for p in primes:
        n, g = 5 * p - 1, p * p
        exponents = factorial_exponents(n)
        assert exponents[p] == 4
        assert 3 * p < n
        actual_power = quotient_count_exponent(exponents, {p: 2})
        predicted_power = len(exponents) - 1
        assert actual_power == predicted_power - 1
        assert 25 * g > n * n
        actual, predicted = 1 << actual_power, 1 << predicted_power
        digest.update(f"{p},{n},{g},{actual},{predicted}\n".encode("ascii"))
        if p <= 37:
            examples.append(
                {
                    "p": p,
                    "n": n,
                    "gcd": g,
                    "proved_gcd_cutoff": n * n // 25,
                    "actual_count": actual,
                    "incorrect_two_layer_prediction": predicted,
                }
            )
    return {
        "prime_range": [5, prime_through],
        "checked_witnesses": len(primes),
        "family": "prime p>=5; n=5p-1; g=p^2",
        "interpretation": (
            "Counterexamples to extending the two-layer table beyond its "
            "quadratic constant; no witness lies in the proved domain."
        ),
        "canonical_records": "ASCII p,n,g,actual_count,predicted_count\\n",
        "sha256": digest.hexdigest(),
        "examples": examples,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Run both exact comparisons and write a reproducible JSON report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-through", type=int, default=30)
    parser.add_argument("--small-through", type=int, default=5000)
    parser.add_argument("--quadratic-through", type=int, default=1000)
    parser.add_argument("--sharpness-prime-through", type=int, default=1000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.full_through < 4:
        parser.error("--full-through must be at least 4")
    if args.small_through < 12:
        parser.error("--small-through must be at least 12")
    if args.quadratic_through < 12:
        parser.error("--quadratic-through must be at least 12")
    if args.sharpness_prime_through < 5:
        parser.error("--sharpness-prime-through must be at least 5")
    report = {
        "schema_version": 1,
        "equation": "m^2 - t^2 = n!; integers m > t >= 1",
        "sampling": "one copy of each positive representation, grouped by gcd(m,t)",
        "arithmetic": "exact Python integers; no floating-point decisions",
        "full_spectra": verify_full_spectra(args.full_through),
        "small_gcds": verify_small_gcds(args.small_through),
        "quadratic_gcds": verify_quadratic_gcds(args.quadratic_through),
        "sharpness": verify_sharpness(args.sharpness_prime_through),
    }
    encoded = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output is None:
        print(encoded, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
        print(f"Wrote {args.output}")
        print(
            f"Full spectra: 4..{args.full_through}; "
            f"small-gcd counts: 4..{args.small_through}; "
            f"quadratic-range counts: 12..{args.quadratic_through}; all checks passed."
        )


if __name__ == "__main__":
    main()
