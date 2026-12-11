"""Exact finite checks for fixed polynomial local-square probes (R1).

Coefficients are listed in increasing powers.  This implementation uses synthetic
division, Legendre's formula and valuation/unit tests.  The companion verifier
uses Taylor coefficients, factorial division and explicit square-residue sets.
No finite check in this script proves an assertion for unbounded n or m.

Run: python3 scripts/unit_shift/polynomial_probe_scan.py --output REPORT.json
"""

# --- Imports --- #
import argparse
import hashlib
import itertools
import json
from collections import Counter
from functools import cache
from math import factorial, gcd, isqrt
from pathlib import Path
from typing import Any

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
Coefficients = tuple[int, ...]


# --- Helpers --- #


################################################################
def normalize(coefficients: Coefficients) -> Coefficients:
    """Remove trailing zero coefficients, retaining (0,) for zero."""
    end = len(coefficients)
    while end > 1 and coefficients[end - 1] == 0:
        end -= 1
    return coefficients[:end]


################################################################
def evaluate(coefficients: Coefficients, value: int) -> int:
    """Evaluate by Horner's rule with integer arithmetic."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


################################################################
def endpoint(coefficients: Coefficients, sign: int) -> tuple[int, int]:
    """Return the order at sign and the value after stripping its factors."""
    current = normalize(coefficients)
    if current == (0,):
        raise ValueError("zero polynomial has no finite order of vanishing")
    order = 0
    while evaluate(current, sign) == 0:
        quotient = [0] * (len(current) - 1)
        quotient[-1] = current[-1]
        for index in range(len(quotient) - 2, -1, -1):
            quotient[index] = current[index + 1] + sign * quotient[index + 1]
        assert current[0] + sign * quotient[0] == 0
        current = tuple(quotient)
        order += 1
    return order, evaluate(current, sign)


################################################################
def square_root(value: int) -> int | None:
    """Return a positive integer square root, or None."""
    if value <= 0:
        return None
    root = isqrt(value)
    return root if root * root == value else None


################################################################
def factor(value: int) -> dict[int, int]:
    """Factor a positive integer by trial division."""
    if value < 1:
        raise ValueError("factor expects a positive integer")
    result: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


################################################################
def valuation(value: int, prime: int) -> int:
    """Return the valuation of a nonzero integer."""
    if value == 0:
        raise ValueError("the valuation of zero is not represented")
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


################################################################
def factorial_valuation(n: int, prime: int) -> int:
    """Use Legendre's formula, independently of factorial construction."""
    result = 0
    while n:
        n //= prime
        result += n
    return result


################################################################
def sufficient_cutoff(endpoints: tuple[tuple[int, int], ...]) -> int:
    """Find the first n satisfying the stated sufficient valuation bounds."""
    roots = [square_root(value) for _, value in endpoints]
    if any(order % 2 for order, _ in endpoints) or None in roots:
        raise ValueError("the polynomial fails the endpoint criterion")
    exponents = [factor(root) for root in roots if root is not None]
    required = {2: 4 + 2 * max(item.get(2, 0) for item in exponents)}
    for item in exponents:
        for prime in item:
            if prime != 2:
                required[prime] = 1 + 2 * max(x.get(prime, 0) for x in exponents)
    n = 2
    while any(factorial_valuation(n, p) < target for p, target in required.items()):
        n += 1
    return n


################################################################
def square_modulo(value: int, prime: int, precision: int) -> bool:
    """Decide squareness modulo p^precision by valuation and unit class."""
    residue = value % (prime**precision)
    if residue == 0:
        return True
    exponent = valuation(residue, prime)
    if exponent % 2:
        return False
    unit = residue // prime**exponent
    if prime == 2:
        return bool(unit % (1 << min(3, precision - exponent)) == 1)
    return bool(pow(unit, (prime - 1) // 2, prime) == 1)


################################################################
@cache
def admissible_residues(n: int, prime: int, precision: int) -> tuple[int, ...]:
    """List residues whose m^2-1 has the required visible valuation."""
    modulus = prime**precision
    condition = prime ** min(factorial_valuation(n, prime), precision)
    return tuple(m for m in range(modulus) if (m * m - 1) % condition == 0)


################################################################
def rejected_witness(coefficients: Coefficients) -> list[Any]:
    """Construct one actual factorial-admissible integer with a local failure."""
    for sign in (-1, 1):
        order, value = endpoint(coefficients, sign)
        if order % 2 or square_root(value) is None:
            break
    else:
        raise ValueError("no failed endpoint")
    if order % 2:
        prime = 2
    else:
        prime = next(
            (p for p, exponent in factor(abs(value)).items() if exponent % 2), 2
        )
    n = max(9, prime)
    factorial_exponent = factorial_valuation(n, prime)
    value_exponent = valuation(value, prime)
    k = max(factorial_exponent, value_exponent + (3 if prime == 2 else 1))
    if order % 2 and (order * k + value_exponent) % 2 == 0:
        k += 1
    # The multiplier p+1 is a unit at p and makes m>1 even at the minus endpoint.
    m = sign + factorial(n) * prime ** (k - factorial_exponent) * (prime + 1)
    output = evaluate(coefficients, m)
    assert (m * m - 1) % factorial(n) == 0
    output_exponent = valuation(output, prime)
    assert output_exponent == order * k + value_exponent
    precision = output_exponent + (3 if prime == 2 else 1)
    assert not square_modulo(output, prime, precision)
    return [list(coefficients), sign, order, value, prime, n, k, m, output, precision]


################################################################
def append_record(digest: Any, record: Any) -> None:
    """Hash canonical compact JSON records with newline separators."""
    digest.update((json.dumps(record, separators=(",", ":")) + "\n").encode())


################################################################
@cache
def prime_list(through: int) -> list[int]:
    """Enumerate primes by trial division for the small experiment range."""
    return [n for n in range(2, through + 1) if factor(n) == {n: 1}]


################################################################
def affine_local(a: int, b: int, n: int, prime: int) -> bool:
    """Check the exact affine ball criterion for endpoints a^2,b^2."""
    slope = (a * a - b * b) // 2
    if slope == 0:
        return True
    exponent = factorial_valuation(n, prime)
    slope_exponent = valuation(slope, prime)
    if prime == 2:
        radius = max(1, exponent - 1)
        return all(
            slope_exponent + radius >= 2 * valuation(x, prime) + 3 for x in (a, b)
        )
    return all(slope_exponent + exponent > 2 * valuation(x, prime) for x in (a, b))


################################################################
def affine_report(max_root: int) -> dict[str, Any]:
    """Find sharp eventual cutoffs in a finite family, with exact local checks."""
    rows: list[dict[str, Any]] = []
    checks = 0
    digest = hashlib.sha256()
    for a in range(1, max_root + 1):
        for b in range(1, a):
            if a % 2 == 0 or b % 2 == 0 or gcd(a, b) != 1:
                continue
            coefficients = ((a * a + b * b) // 2, (a * a - b * b) // 2)
            bound = sufficient_cutoff(((0, b * b), (0, a * a)))
            failures: list[int] = []
            for n in range(2, bound + 1):
                passed = True
                for prime in prime_list(n):
                    local = affine_local(a, b, n, prime)
                    precision = 2 * max(valuation(a, prime), valuation(b, prime)) + (
                        3 if prime == 2 else 2
                    )
                    residues = admissible_residues(n, prime, precision)
                    residue_results = [
                        square_modulo(evaluate(coefficients, m), prime, precision)
                        for m in residues
                    ]
                    observed = all(residue_results)
                    assert observed == local, (a, b, n, prime)
                    checks += len(residues)
                    append_record(
                        digest, [a, b, n, prime, precision, local, len(residues)]
                    )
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
    return {
        "max_endpoint_root": max_root,
        "primitive_odd_positive_roots_a_gt_b": True,
        "rows": rows,
        "residue_checks": checks,
        "sha256": digest.hexdigest(),
    }


# --- Computation --- #


################################################################
def build_report(
    radius: int = 3, degree: int = 4, max_root: int = 21
) -> dict[str, Any]:
    """Build a deterministic bounded certificate and its record-stream hashes."""
    windows = [(2, 8), (3, 6), (5, 4), (7, 3), (11, 2), (13, 2)]
    classification_digest = hashlib.sha256()
    local_digest = hashlib.sha256()
    witness_digest = hashlib.sha256()
    counts: Counter[str] = Counter()
    cutoff_counts: Counter[int] = Counter()
    local_checks = 0
    witness_count = 0
    for raw in itertools.product(range(-radius, radius + 1), repeat=degree + 1):
        coefficients = normalize(raw)
        counts["total"] += 1
        if coefficients == (0,):
            append_record(classification_digest, [list(coefficients), [], True, 2])
            counts["zero"] += 1
            continue
        endpoints = tuple(endpoint(coefficients, sign) for sign in (-1, 1))
        blind = all(
            order % 2 == 0 and square_root(value) is not None
            for order, value in endpoints
        )
        cutoff = sufficient_cutoff(endpoints) if blind else None
        append_record(
            classification_digest,
            [list(coefficients), [list(x) for x in endpoints], blind, cutoff],
        )
        if not blind:
            counts["rejected"] += 1
            witness = rejected_witness(coefficients)
            append_record(witness_digest, witness)
            witness_count += 1
            continue
        counts["accepted_nonzero"] += 1
        assert cutoff is not None
        cutoff_counts[cutoff] += 1
        for prime, precision in windows:
            if prime > cutoff:
                continue
            residues = admissible_residues(cutoff, prime, precision)
            for m in residues:
                result = square_modulo(evaluate(coefficients, m), prime, precision)
                assert result, (coefficients, cutoff, prime, precision, m)
                append_record(
                    local_digest,
                    [list(coefficients), cutoff, prime, precision, m, result],
                )
            local_checks += len(residues)
    special_m = 40321
    special_value = evaluate((5, 4), special_m)
    assert (special_m * special_m - 1) % factorial(8) == 0
    assert not square_modulo(special_value, 3, 3)
    return {
        "schema": "R1-polynomial-local-blindness-v1",
        "scope": (
            "Finite checks only; the universal theorem requires the written proof."
        ),
        "parameters": {
            "coefficient_radius": radius,
            "maximum_degree": degree,
            "windows": [list(x) for x in windows],
        },
        "classification": {
            "counts": dict(sorted(counts.items())),
            "sufficient_cutoff_counts": {
                str(k): v for k, v in sorted(cutoff_counts.items())
            },
            "sha256": classification_digest.hexdigest(),
        },
        "accepted_local_residues": {
            "checks": local_checks,
            "sha256": local_digest.hexdigest(),
        },
        "rejected_constructive_witnesses": {
            "count": witness_count,
            "sha256": witness_digest.hexdigest(),
        },
        "affine_probes": affine_report(max_root),
        "four_x_plus_five": {
            "sufficient_cutoff": 9,
            "sharp_tail_cutoff": 9,
            "failure": {
                "n": 8,
                "m": special_m,
                "value": special_value,
                "prime": 3,
                "modulus": 27,
                "residue": special_value % 27,
            },
        },
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write or display the reproducible finite-check certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, default=3)
    parser.add_argument("--degree", type=int, default=4)
    parser.add_argument("--max-root", type=int, default=21)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.radius < 1 or args.degree < 0 or args.max_root < 3:
        parser.error("radius >=1, degree >=0 and max-root >=3 are required")
    report = build_report(args.radius, args.degree, args.max_root)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.write_text(rendered)
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "sha256": hashlib.sha256(rendered.encode()).hexdigest(),
                    "counts": report["classification"]["counts"],
                    "local_checks": report["accepted_local_residues"]["checks"],
                },
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
