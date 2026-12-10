"""Independently enclose random-split moments with directed Decimal arithmetic.

This verifier imports no code from split_exact_check.py.  It generates primes
by trial division, obtains factorial exponents from base-p digit sums, and uses
correctly rounded Decimal.ln with adjacent representable numbers as bounds.
All subsequent interval operations round outward.  Its narrower enclosures
must lie inside the primary integer-atanh certificate, checked by exact rational
cross multiplication.  The infinite tail inequalities are stated in the report.
"""

# --- Imports --- #
import argparse
import json
from decimal import ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN, Context, Decimal
from hashlib import sha256
from pathlib import Path
from typing import Any

# --- Types --- #
Interval = tuple[Decimal, Decimal]
# --- Configuration --- #
PRECISION = 50
DOWN = Context(prec=PRECISION, rounding=ROUND_FLOOR)
UP = Context(prec=PRECISION, rounding=ROUND_CEILING)
NEAREST = Context(prec=PRECISION, rounding=ROUND_HALF_EVEN)


# --- Helpers --- #


################################################################
def number(value: int) -> Interval:
    """Embed an integer as an exact interval."""
    return Decimal(value), Decimal(value)


################################################################
def add(left: Interval, right: Interval) -> Interval:
    """Add intervals, rounding each endpoint outward."""
    return DOWN.add(left[0], right[0]), UP.add(left[1], right[1])


################################################################
def subtract(left: Interval, right: Interval) -> Interval:
    """Subtract intervals with the reversed right endpoints."""
    return DOWN.subtract(left[0], right[1]), UP.subtract(left[1], right[0])


################################################################
def multiply(left: Interval, right: Interval) -> Interval:
    """Multiply intervals without a sign restriction."""
    return (
        min(DOWN.multiply(x, y) for x in left for y in right),
        max(UP.multiply(x, y) for x in left for y in right),
    )


################################################################
def divide(left: Interval, right: Interval) -> Interval:
    """Divide intervals whose denominator is strictly positive."""
    if right[0] <= 0:
        raise ValueError("interval division requires a positive denominator")
    return (
        min(DOWN.divide(x, y) for x in left for y in right),
        max(UP.divide(x, y) for x in left for y in right),
    )


################################################################
def square(value: Interval) -> Interval:
    """Square a nonnegative interval with directed multiplication."""
    if value[0] < 0:
        raise ValueError("square expects a nonnegative interval")
    return DOWN.multiply(value[0], value[0]), UP.multiply(value[1], value[1])


################################################################
def logarithm(value: int) -> Interval:
    """Enclose log(value) around its correctly rounded nearest Decimal value."""
    rounded = NEAREST.ln(Decimal(value))
    return DOWN.next_minus(rounded), UP.next_plus(rounded)


################################################################
def trial_primes(bound: int) -> list[int]:
    """Generate primes independently by division by preceding primes."""
    primes = [2] if bound >= 2 else []
    for candidate in range(3, bound + 1, 2):
        for prime in primes:
            if prime * prime > candidate:
                primes.append(candidate)
                break
            if candidate % prime == 0:
                break
    return primes


################################################################
def digit_exponent(n: int, prime: int) -> int:
    """Compute v_p(n!) from its base-p digit sum, independently of floor sums."""
    value, digit_sum = n, 0
    while value:
        value, digit = divmod(value, prime)
        digit_sum += digit
    return (n - digit_sum) // (prime - 1)


################################################################
def sum_moments(weights: list[Interval]) -> tuple[Interval, Interval]:
    """Enclose the sums of squared and fourth-power weights."""
    second, fourth = number(0), number(0)
    for weight in weights:
        term = square(weight)
        second = add(second, term)
        fourth = add(fourth, square(term))
    return second, fourth


################################################################
def moments(second: Interval, fourth: Interval) -> dict[str, Interval]:
    """Convert coefficient sums to the five reported moment quantities."""
    cumulant = multiply(number(-2), fourth)
    return {
        "variance": second,
        "sum_fourth_weights": fourth,
        "fourth_cumulant": cumulant,
        "fourth_moment": add(multiply(number(3), square(second)), cumulant),
        "excess_kurtosis": divide(cumulant, square(second)),
    }


################################################################
def tail_bounds(cutoff: int) -> tuple[Decimal, Decimal]:
    """Enclose all-integer integral upper bounds on the two infinite tails."""
    if cutoff < 3:
        raise ValueError("the monotone integral tail bound requires cutoff >= 3")
    log_value = logarithm(cutoff)
    log2 = square(log_value)
    log3 = multiply(log2, log_value)
    log4 = square(log2)
    factor2 = square(divide(number(cutoff + 1), number(cutoff)))
    polynomial2 = add(add(log2, multiply(number(2), log_value)), number(2))
    second = divide(multiply(factor2, polynomial2), number(cutoff))
    polynomial4 = add(
        add(divide(log4, number(3)), divide(multiply(number(4), log3), number(9))),
        add(
            divide(multiply(number(4), log2), number(9)),
            add(
                divide(multiply(number(8), log_value), number(27)),
                divide(number(8), number(81)),
            ),
        ),
    )
    fourth = divide(multiply(square(factor2), polynomial4), number(cutoff**3))
    return second[1], fourth[1]


################################################################
def contained(value: Interval, certificate: dict[str, str], label: str) -> None:
    """Check interval containment by exact integer cross multiplication."""
    low = int(certificate["lower_numerator"])
    high = int(certificate["upper_numerator"])
    denominator = int(certificate["denominator"])
    if denominator <= 0 or low > high:
        raise ValueError(f"invalid primary rational interval: {label}")
    for endpoint, lower in ((value[0], True), (value[1], False)):
        numerator, divisor = endpoint.as_integer_ratio()
        if lower and numerator * denominator < low * divisor:
            raise AssertionError(f"independent lower endpoint outside {label}")
        if not lower and numerator * denominator > high * divisor:
            raise AssertionError(f"independent upper endpoint outside {label}")


################################################################
def display(values: dict[str, Interval]) -> dict[str, list[str]]:
    """Serialize exact decimal endpoints, retaining all calculated digits."""
    return {name: [str(value[0]), str(value[1])] for name, value in values.items()}


# --- Verification --- #


################################################################
def verify(primary: dict[str, Any]) -> dict[str, Any]:
    """Independently check every moment and finite coupling-error enclosure."""
    data = primary["moments"]
    cutoff = int(data["prime_cutoff"])
    indices = [int(row["n"]) for row in data["finite"]]
    error_indices = [int(row["n"]) for row in data["finite_coupling_errors"]]
    bound = max([cutoff, *indices, *error_indices])
    primes = trial_primes(bound)
    logs = {prime: logarithm(prime) for prime in primes}
    finite = []
    total_checks = 0
    for row in data["finite"]:
        n = int(row["n"])
        weights = [
            divide(
                multiply(number(digit_exponent(n, p) - 2 * (p == 2)), logs[p]),
                number(n),
            )
            for p in primes
            if p <= n
        ]
        result = moments(*sum_moments(weights))
        for name, value in result.items():
            contained(value, row[name], f"n={n} {name}")
            total_checks += 1
        finite.append({"n": n, **display(result)})
    weights = [divide(logs[p], number(p - 1)) for p in primes if p <= cutoff]
    second, fourth = sum_moments(weights)
    second_tail, fourth_tail = tail_bounds(cutoff)
    contained((Decimal(0), second_tail), data["variance_tail_upper"], "variance tail")
    contained(
        (Decimal(0), fourth_tail),
        data["fourth_weight_tail_upper"],
        "fourth-power weight tail",
    )
    total_checks += 2
    limit = moments(
        (second[0], UP.add(second[1], second_tail)),
        (fourth[0], UP.add(fourth[1], fourth_tail)),
    )
    for name, value in limit.items():
        contained(value, data["limit"][name], f"limit {name}")
        total_checks += 1
    errors = []
    for row in data["finite_coupling_errors"]:
        n = int(row["n"])
        weights = []
        for p in primes:
            if p > n:
                break
            exponent = digit_exponent(n, p) - 2 * (p == 2)
            coefficient = divide(number(n - exponent * (p - 1)), number(n * (p - 1)))
            weights.append(multiply(coefficient, logs[p]))
        partial, _ = sum_moments(weights)
        normalized = divide(multiply(number(n), partial), logarithm(n))
        values = {
            "finite_coefficient_error": partial,
            "n_times_error_over_log_n": normalized,
        }
        # The names in the certificate are deliberately checked explicitly.
        contained(partial, row["finite_coefficient_error"], f"inside error n={n}")
        contained(
            normalized, row["n_times_error_over_log_n"], f"normalized error n={n}"
        )
        total_checks += 2
        errors.append({"n": n, **display(values)})
    return {
        "schema": "random-split-decimal-verification-v1",
        "precision": PRECISION,
        "method": "trial primes, digit-sum valuations, directed Decimal.ln intervals",
        "intervals_checked": total_checks,
        "prime_count": len(primes),
        "prime_cutoff": cutoff,
        "tail_upper_bounds": {
            "variance": str(second_tail),
            "sum_fourth_weights": str(fourth_tail),
        },
        "tail_method": (
            "For P >= 3, replace primes by all integers > P, bound "
            "m/(m-1) <= (P+1)/P, then integrate log(x)^j/x^j from P "
            "to infinity for j=2 and j=4."
        ),
        "finite": finite,
        "limit": display(limit),
        "finite_coupling_errors": errors,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify a primary certificate and write the independent interval report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = args.certificate.read_bytes()
    primary = json.loads(raw)
    if primary.get("schema") != "random-coprime-split-exact-v1":
        parser.error("unrecognized primary certificate")
    result = verify(primary)
    result["primary_file_sha256"] = sha256(raw).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(
        f"verified {result['intervals_checked']} rational enclosures; "
        f"independent primes={result['prime_count']} precision={PRECISION}"
    )


if __name__ == "__main__":
    main()
