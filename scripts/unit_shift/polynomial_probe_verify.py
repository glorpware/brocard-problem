"""Independently replay the finite R1 polynomial-probe certificate.

This script does not import polynomial_probe_scan.py. It uses binomial Taylor
coefficients, direct factorial division, power-sum evaluation, and enumerated
square residues. The affine checks enumerate local residue classes without using
the affine ball criterion used by the generating implementation.

Run: python3 scripts/unit_shift/polynomial_probe_verify.py REPORT.json
"""

# --- Imports --- #
import argparse
import hashlib
import itertools
import json
from collections import Counter
from functools import cache
from math import comb, factorial, gcd, isqrt
from pathlib import Path
from typing import Any

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def coefficients_without_trailing_zeros(values: tuple[int, ...]) -> tuple[int, ...]:
    """Normalize the fixed-length coefficient-grid representation."""
    nonzero_positions = [position for position, value in enumerate(values) if value]
    return values[: max(nonzero_positions) + 1] if nonzero_positions else (0,)


################################################################
def power_sum(coefficients: tuple[int, ...], value: int) -> int:
    """Evaluate with explicit powers, independently of Horner evaluation."""
    return sum(
        coefficient * value**index for index, coefficient in enumerate(coefficients)
    )


################################################################
def taylor_endpoint(coefficients: tuple[int, ...], sign: int) -> tuple[int, int]:
    """Read the first nonzero coefficient of F(sign+Y) by the binomial theorem."""
    for order in range(len(coefficients)):
        value = sum(
            coefficients[index] * comb(index, order) * sign ** (index - order)
            for index in range(order, len(coefficients))
        )
        if value:
            return order, value
    raise ValueError("zero polynomial")


################################################################
def exponent_and_unit(value: int, prime: int) -> tuple[int, int]:
    """Divide an actual integer, retaining the sign of its unit."""
    if value == 0:
        raise ValueError("zero has no finite exponent")
    exponent = 0
    while True:
        quotient, remainder = divmod(value, prime)
        if remainder:
            return exponent, value
        exponent += 1
        value = quotient


################################################################
def positive_square(value: int) -> bool:
    """Check a positive integral square without a floating-point approximation."""
    return value > 0 and isqrt(value) ** 2 == value


################################################################
def primes(through: int) -> list[int]:
    """Build a small sieve independently of the generator's trial factorization."""
    flags = [True] * (through + 1)
    if through >= 0:
        flags[0] = False
    if through >= 1:
        flags[1] = False
    for prime in range(2, isqrt(through) + 1):
        if flags[prime]:
            for multiple in range(prime * prime, through + 1, prime):
                flags[multiple] = False
    return [index for index, flag in enumerate(flags) if flag]


################################################################
def sufficient_bound(endpoints: tuple[tuple[int, int], ...]) -> int:
    """Replay the sufficient bound using full factorials and direct division."""
    roots = [isqrt(value) for _, value in endpoints]
    relevant = [2] + [
        p for p in primes(max(roots)) if p != 2 and any(root % p == 0 for root in roots)
    ]
    for n in itertools.count(2):
        n_factorial = factorial(n)
        if all(
            exponent_and_unit(n_factorial, prime)[0]
            >= (4 if prime == 2 else 1)
            + 2 * max(exponent_and_unit(root, prime)[0] for root in roots)
            for prime in relevant
        ):
            return n
    raise AssertionError("unreachable")


################################################################
@cache
def square_residues(modulus: int) -> frozenset[int]:
    """Enumerate the image of squaring, with no quadratic-character formula."""
    return frozenset(value * value % modulus for value in range(modulus))


################################################################
@cache
def admissible_classes(n: int, prime: int, precision: int) -> tuple[int, ...]:
    """Enumerate m^2=1 modulo gcd(n!,p^precision)."""
    modulus = prime**precision
    needed = gcd(factorial(n), modulus)
    return tuple(value for value in range(modulus) if (value * value - 1) % needed == 0)


################################################################
def record(digest: Any, value: Any) -> None:
    """Use the documented canonical JSON-lines digest format."""
    digest.update(json.dumps(value, separators=(",", ":")).encode() + b"\n")


################################################################
def converse_record(coefficients: tuple[int, ...]) -> list[Any]:
    """Rebuild and independently check a rejected polynomial's integer witness."""
    for sign in (-1, 1):
        order, value = taylor_endpoint(coefficients, sign)
        if order % 2 or not positive_square(value):
            break
    else:
        raise ValueError("accepted polynomial")
    candidates = [
        prime for prime in primes(abs(value)) if exponent_and_unit(value, prime)[0] % 2
    ]
    prime = 2 if order % 2 or not candidates else candidates[0]
    n = max(9, prime)
    n_factorial = factorial(n)
    e_factorial = exponent_and_unit(n_factorial, prime)[0]
    e_value = exponent_and_unit(value, prime)[0]
    k = max(e_factorial, e_value + (3 if prime == 2 else 1))
    if order % 2 and (order * k + e_value) % 2 == 0:
        k += 1
    m = sign + n_factorial * prime ** (k - e_factorial) * (prime + 1)
    output = power_sum(coefficients, m)
    exponent, unit = exponent_and_unit(output, prime)
    assert m > 1
    assert (m * m - 1) % n_factorial == 0
    assert exponent == order * k + e_value
    unit_modulus = 8 if prime == 2 else prime
    nonsquare = exponent % 2 == 1 or unit % unit_modulus not in square_residues(
        unit_modulus
    )
    assert nonsquare, (coefficients, n, m, prime)
    precision = exponent + (3 if prime == 2 else 1)
    return [list(coefficients), sign, order, value, prime, n, k, m, output, precision]


################################################################
def verify_affines(expected: dict[str, Any]) -> None:
    """Rebuild every affine failure list by literal modular enumeration."""
    digest = hashlib.sha256()
    rows: list[dict[str, Any]] = []
    checks = 0
    for a in range(1, expected["max_endpoint_root"] + 1):
        for b in range(1, a):
            if a % 2 == 0 or b % 2 == 0 or gcd(a, b) != 1:
                continue
            coefficients = ((a * a + b * b) // 2, (a * a - b * b) // 2)
            bound = sufficient_bound(((0, b * b), (0, a * a)))
            failures: list[int] = []
            for n in range(2, bound + 1):
                passed = True
                for prime in primes(n):
                    precision = 2 * max(
                        exponent_and_unit(a, prime)[0], exponent_and_unit(b, prime)[0]
                    ) + (3 if prime == 2 else 2)
                    modulus = prime**precision
                    classes = admissible_classes(n, prime, precision)
                    squares = square_residues(modulus)
                    residue_results = [
                        power_sum(coefficients, m) % modulus in squares for m in classes
                    ]
                    local = all(residue_results)
                    checks += len(classes)
                    record(digest, [a, b, n, prime, precision, local, len(classes)])
                    passed = passed and local
                if not passed:
                    failures.append(n)
            rows.append(
                {
                    "a": a,
                    "b": b,
                    "coefficients": list(coefficients),
                    "sufficient_cutoff": bound,
                    "sharp_tail_cutoff_from_n_2": max(failures, default=1) + 1,
                    "failing_n_from_2": failures,
                }
            )
    assert expected == {
        "max_endpoint_root": expected["max_endpoint_root"],
        "primitive_odd_positive_roots_a_gt_b": True,
        "rows": rows,
        "residue_checks": checks,
        "sha256": digest.hexdigest(),
    }


# --- Verification --- #


################################################################
def verify(report: dict[str, Any]) -> dict[str, Any]:
    """Replay all documented finite domains, comparing exact record hashes."""
    assert report["schema"] == "R1-polynomial-local-blindness-v1"
    radius = report["parameters"]["coefficient_radius"]
    degree = report["parameters"]["maximum_degree"]
    windows = report["parameters"]["windows"]
    classification_digest = hashlib.sha256()
    local_digest = hashlib.sha256()
    witness_digest = hashlib.sha256()
    counts: Counter[str] = Counter()
    cutoff_counts: Counter[int] = Counter()
    local_checks = 0
    witness_count = 0
    for raw in itertools.product(range(-radius, radius + 1), repeat=degree + 1):
        coefficients = coefficients_without_trailing_zeros(raw)
        counts["total"] += 1
        if coefficients == (0,):
            counts["zero"] += 1
            record(classification_digest, [list(coefficients), [], True, 2])
            continue
        endpoints = tuple(taylor_endpoint(coefficients, sign) for sign in (-1, 1))
        blind = all(
            order % 2 == 0 and positive_square(value) for order, value in endpoints
        )
        cutoff = sufficient_bound(endpoints) if blind else None
        record(
            classification_digest,
            [list(coefficients), [list(x) for x in endpoints], blind, cutoff],
        )
        if not blind:
            counts["rejected"] += 1
            record(witness_digest, converse_record(coefficients))
            witness_count += 1
            continue
        counts["accepted_nonzero"] += 1
        assert cutoff is not None
        cutoff_counts[cutoff] += 1
        for prime, precision in windows:
            if prime > cutoff:
                continue
            modulus = prime**precision
            squares = square_residues(modulus)
            classes = admissible_classes(cutoff, prime, precision)
            for m in classes:
                passed = power_sum(coefficients, m) % modulus in squares
                assert passed, (coefficients, cutoff, prime, precision, m)
                record(
                    local_digest,
                    [list(coefficients), cutoff, prime, precision, m, passed],
                )
            local_checks += len(classes)
    assert report["classification"] == {
        "counts": dict(sorted(counts.items())),
        "sufficient_cutoff_counts": {
            str(k): v for k, v in sorted(cutoff_counts.items())
        },
        "sha256": classification_digest.hexdigest(),
    }
    assert report["accepted_local_residues"] == {
        "checks": local_checks,
        "sha256": local_digest.hexdigest(),
    }
    assert report["rejected_constructive_witnesses"] == {
        "count": witness_count,
        "sha256": witness_digest.hexdigest(),
    }
    verify_affines(report["affine_probes"])
    special_affine = next(
        row for row in report["affine_probes"]["rows"] if row["coefficients"] == [5, 4]
    )
    assert (
        report["four_x_plus_five"]["sufficient_cutoff"]
        == special_affine["sufficient_cutoff"]
        == 9
    )
    assert (
        report["four_x_plus_five"]["sharp_tail_cutoff"]
        == special_affine["sharp_tail_cutoff_from_n_2"]
        == 9
    )
    failure = report["four_x_plus_five"]["failure"]
    assert failure["n"] == 8
    assert failure["m"] == factorial(8) + 1
    assert failure["prime"] == 3
    assert failure["modulus"] == 27
    assert failure["m"] > 1
    assert (failure["m"] ** 2 - 1) % factorial(failure["n"]) == 0
    assert failure["value"] == 4 * failure["m"] + 5
    assert failure["residue"] == failure["value"] % failure["modulus"]
    assert failure["residue"] not in square_residues(failure["modulus"])
    return {
        "verified": True,
        "classification_counts": dict(sorted(counts.items())),
        "local_residue_checks": local_checks,
        "constructive_witnesses": witness_count,
        "affine_probes": len(report["affine_probes"]["rows"]),
        "affine_residue_checks": report["affine_probes"]["residue_checks"],
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Read a certificate and print only the independently verified counts."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    report = json.loads(args.report.read_text())
    print(json.dumps(verify(report), sort_keys=True))


if __name__ == "__main__":
    main()
