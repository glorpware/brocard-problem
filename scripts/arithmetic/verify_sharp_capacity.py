#!/usr/bin/env python3
"""Independent exact verification of the weighted-prime capacity input.

Only integer arithmetic is used.  Prime generation is segmented; the base
primes are established by trial division.  Logarithms are bounded term by
term with exact integer powers, rather than by propagated fixed-point powers.
Run with --output FILE.  No repository files or claims are modified.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from collections.abc import Iterator
from math import isqrt
from pathlib import Path

SCALE = 10**20
TERMS = 24
CONSTANT = 57721 * (SCALE // 100000)


# --- Helpers --- #


################################################################
def require(condition: object, message: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not condition:
        raise ArithmeticError(message)


################################################################
def trial_primes(limit: int) -> list[int]:
    """Generate base primes by trial division."""
    found: list[int] = []
    for candidate in range(2, limit + 1):
        prime = True
        for divisor in found:
            if divisor * divisor > candidate:
                break
            if candidate % divisor == 0:
                prime = False
                break
        if prime:
            found.append(candidate)
    return found


################################################################
def segmented_primes(limit: int, block_size: int = 32768) -> Iterator[int]:
    """Yield primes in order while sieving one block at a time."""
    bases = trial_primes(isqrt(limit))
    for left in range(2, limit + 1, block_size):
        right = min(limit + 1, left + block_size)
        flags = bytearray(b"\x01") * (right - left)
        for prime in bases:
            if prime * prime >= right:
                break
            first = max(prime * prime, ((left + prime - 1) // prime) * prime)
            if first < right:
                flags[first - left : right - left : prime] = b"\x00" * (
                    (right - 1 - first) // prime + 1
                )
        for offset, flag in enumerate(flags):
            if flag:
                yield left + offset


################################################################
def reduced_log_bounds(numerator: int, denominator: int) -> tuple[int, int]:
    """Bound log(numerator/denominator) for 1 <= ratio <= 2.

    With z=(numerator-denominator)/(numerator+denominator), truncate
    2 sum z^(2j+1)/(2j+1).  Each term is rounded down independently;
    its lost fraction is <1/SCALE.  The tail is bounded using z<=1/3.
    """
    require(denominator <= numerator <= 2 * denominator, "log domain")
    a, b = numerator - denominator, numerator + denominator
    an, bn = a, b
    a2, b2 = a * a, b * b
    lower = 0
    for index in range(TERMS):
        lower += (2 * SCALE * an) // ((2 * index + 1) * bn)
        an *= a2
        bn *= b2
    # Universal tail <= 9/[4(2T+1)3^(2T+1)] <= 1/SCALE.
    tail_num = 9 * SCALE
    tail_den = 4 * (2 * TERMS + 1) * 3 ** (2 * TERMS + 1)
    tail_units = (tail_num + tail_den - 1) // tail_den
    require(tail_units == 1, "unexpected log precision")
    return lower, lower + TERMS + tail_units


LOG2 = reduced_log_bounds(2, 1)


################################################################
def log_bounds(value: int) -> tuple[int, int]:
    """Bound the scaled natural logarithm by binary range reduction."""
    require(value >= 1, "positive log argument")
    power = value.bit_length() - 1
    base = 1 << power
    lower, upper = reduced_log_bounds(value, base)
    return lower + power * LOG2[0], upper + power * LOG2[1]


################################################################
def scaled_decimal(value: int) -> str:
    """Format a fixed-point integer with twenty fractional digits."""
    sign = "-" if value < 0 else ""
    value = abs(value)
    return f"{sign}{value // SCALE}.{value % SCALE:020d}"


################################################################
def weighted_prime_certificate(
    lower_endpoint: int, upper_endpoint: int
) -> dict[str, object]:
    """Check the weighted prime inequality at all relevant endpoints."""
    require(2 <= lower_endpoint <= upper_endpoint, "range")
    prime_digest = hashlib.sha256()
    endpoint_digest = hashlib.sha256()
    sum_lower = sum_upper = 0
    prime_count = endpoint_count = 0
    min_units: int | None = None
    min_record: dict[str, int | str] | None = None
    start_record = None
    previous = 0

    ################################################################
    def check_endpoint(endpoint: int, log_interval: tuple[int, int], side: str) -> None:
        """Record the endpoint margin and update the smallest lower bound."""
        nonlocal endpoint_count, min_units, min_record
        lower_log, upper_log = log_interval
        lo = sum_lower - upper_log + CONSTANT
        hi = sum_upper - lower_log + CONSTANT
        require(lo > 0, f"failed lower margin at {endpoint}{side}: {lo}")
        endpoint_count += 1
        endpoint_digest.update(f"{endpoint},{side},{lo},{hi}\n".encode("ascii"))
        if min_units is None or lo < min_units:
            min_units = lo
            min_record = {
                "endpoint": endpoint,
                "side": side,
                "lower_numerator": lo,
                "upper_numerator": hi,
                "denominator": SCALE,
                "lower_decimal": scaled_decimal(lo),
                "upper_decimal": scaled_decimal(hi),
            }

    for prime in segmented_primes(upper_endpoint):
        require(prime > previous, "prime ordering")
        previous = prime
        prime_count += 1
        prime_digest.update(f"{prime}\n".encode("ascii"))
        logs = log_bounds(prime)
        if prime > lower_endpoint and start_record is None:
            logs_at_start = log_bounds(lower_endpoint)
            lo = sum_lower - logs_at_start[1] + CONSTANT
            hi = sum_upper - logs_at_start[0] + CONSTANT
            require(lo > 0, "start endpoint")
            start_record = [lo, hi]
        if prime >= lower_endpoint:
            check_endpoint(prime, logs, "left-limit")
        sum_lower += logs[0] // (prime - 1)
        sum_upper += (logs[1] + prime - 2) // (prime - 1)

    check_endpoint(upper_endpoint, log_bounds(upper_endpoint), "at")
    return {
        "statement": "sum_{p<=x} log(p)/(p-1) > log(x)-57721/100000 "
        "for every real x in the stated closed interval",
        "interval": [lower_endpoint, upper_endpoint],
        "prime_method": "segmented Eratosthenes; trial-divided base primes",
        "log_method": "24 atanh terms, each exact rational term "
        "rounded independently on a 10^20 grid; universal geometric tail",
        "prime_count_through_upper": prime_count,
        "last_prime": previous,
        "prime_list_sha256": prime_digest.hexdigest(),
        "tested_right_endpoints": endpoint_count,
        "endpoint_interval_sha256": endpoint_digest.hexdigest(),
        "minimum_certified_margin": min_record,
        "start_margin_numerators": start_record,
        "final_weighted_sum_interval_numerators": [sum_lower, sum_upper],
        "interval_denominator": SCALE,
    }


################################################################
def factor_increment(value: int, primes: list[int], valuations: dict[int, int]) -> None:
    """Accumulate one more factor into the factorial valuations."""
    residual = value
    for prime in primes:
        if prime * prime > residual:
            break
        while residual % prime == 0:
            valuations[prime] = valuations.get(prime, 0) + 1
            residual //= prime
    if residual > 1:
        valuations[residual] = valuations.get(residual, 0) + 1


################################################################
def layer_identity_certificate(limit: int) -> dict[str, object]:
    """Compare factorial layers with independent primorial quotients."""
    primes = trial_primes(limit)
    prime_set = set(primes)
    primorial = [1] * (limit + 1)
    for value in range(1, limit + 1):
        primorial[value] = primorial[value - 1]
        if value in prime_set:
            primorial[value] *= value
    valuations: dict[int, int] = {}
    digest = hashlib.sha256()
    cases = 0
    failures = []
    prime_square_controls = {9: 3, 25: 5, 49: 7, 121: 11}
    for n in range(1, limit + 1):
        factor_increment(n, primes, valuations)
        if n < 4:
            continue
        for k in range(1, isqrt(n)):
            direct = 1
            for prime, exponent in valuations.items():
                if prime != 2 and exponent <= k:
                    direct *= prime**exponent
            denominator = primorial[n // (k + 1)]
            tail = 1
            for j in range(1, k + 1):
                quotient, remainder = divmod(primorial[n // j], denominator)
                require(remainder == 0, "primorial quotient")
                tail *= quotient
            require(direct == tail, f"layer identity failed at n={n}, k={k}")
            digest.update(f"{n},{k},{direct}\n".encode("ascii"))
            cases += 1
        if n in prime_square_controls:
            k = prime_square_controls[n]
            direct = 1
            for prime, exponent in valuations.items():
                if prime != 2 and exponent <= k:
                    direct *= prime**exponent
            denominator = primorial[n // (k + 1)]
            tail = 1
            for j in range(1, k + 1):
                tail *= primorial[n // j] // denominator
            require(direct != tail, "missing out-of-domain failure")
            failures.append({"n": n, "k": k, "direct": str(direct), "tail": str(tail)})
    return {
        "range": {"n_min": 4, "n_max": limit, "k": "1<=k<isqrt(n)"},
        "method_a": "trial factor every successive integer; "
        "accumulate exact factorial valuations; multiply eligible odd blocks",
        "method_b": "integer primorial quotient products",
        "matching_profiles": cases,
        "profile_sha256": digest.hexdigest(),
        "out_of_domain_counterexamples": failures,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Produce both weighted-prime and layer identity certificates."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--lower", type=int, default=34000)
    parser.add_argument("--upper", type=int, default=3600000)
    parser.add_argument("--layer-limit", type=int, default=1000)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    report = {
        "schema": "independent-exponent-capacity-check-v1",
        "weighted_prime_certificate": weighted_prime_certificate(
            arguments.lower, arguments.upper
        ),
        "layer_identity_certificate": layer_identity_certificate(arguments.layer_limit),
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if arguments.output:
        arguments.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
