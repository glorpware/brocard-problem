#!/usr/bin/env python3
"""Finite exact checks of the Padé Hasse denominator and degree assertion.

For Q_B(z)=prod(1-j*z, j=1..B), f_J=Q_J**(-1/r), and P in Z[z],
compare the polynomial

    M_k = r**(2*k) * Q_B**k * (P*f_J)^(k) / (k! * f_J)

by two algebraically independent methods:

* Dense rational differential recurrence, using f_J'/f_J.
* Sparse coefficient extraction from P(z+r^2*u) times the shifted
  binomial products, with Q_B**k cleared before multiplying the series.

The second method does not call the first method or its dense polynomial
operations. Both use only Python's standard library and exact fractions.
Monomial inputs cover all polynomials of the stated bounded degree by
linearity; signed and zero inputs are also tested explicitly. This is a
finite regression certificate, not a proof of the general assertion.

Run from any directory:
    python scripts/analysis/verify_pade_hasse.py --output REPORT.json
    python scripts/analysis/verify_pade_hasse.py --check REPORT.json
Use --smoke for the initial, smaller grid.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Iterable
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

# --- Types --- #

Dense = tuple[Fraction, ...]
Sparse = dict[int, Fraction]


# --- Helpers --- #


################################################################
def trim(a: Iterable[Fraction | int]) -> Dense:
    """Normalize a dense rational polynomial; the zero polynomial is ()."""
    out = [Fraction(x) for x in a]
    while out and not out[-1]:
        out.pop()
    return tuple(out)


################################################################
def dense_add(a: Dense, b: Dense) -> Dense:
    """Add dense rational polynomials."""
    return trim(
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    )


################################################################
def dense_scale(a: Dense, c: Fraction | int) -> Dense:
    """Multiply a dense polynomial by a scalar."""
    return trim(x * c for x in a)


################################################################
def dense_mul(a: Dense, b: Dense) -> Dense:
    """Multiply dense rational polynomials."""
    if not a or not b:
        return ()
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


################################################################
def dense_derivative(a: Dense) -> Dense:
    """Differentiate a dense rational polynomial."""
    return trim(i * a[i] for i in range(1, len(a)))


################################################################
def recurrence_polynomials(
    r: int, b: int, jmax: int, p: Dense, kmax: int
) -> list[Dense]:
    """Method A: compute M_0,...,M_kmax by a rational differential recurrence."""
    q: Dense = (Fraction(1),)
    for j in range(1, b + 1):
        q = dense_mul(q, (Fraction(1), Fraction(-j)))
    qprime = dense_derivative(q)
    qlog: Dense = ()
    for j in range(1, jmax + 1):
        quotient: Dense = (Fraction(1),)
        for ell in range(1, b + 1):
            if ell != j:
                quotient = dense_mul(quotient, (Fraction(1), Fraction(-ell)))
        qlog = dense_add(qlog, dense_scale(quotient, Fraction(j, r)))
    result = [p]
    for k in range(kmax):
        # M_(k+1)=r^2/(k+1) [Q M_k' +(Q f'/f-k Q')M_k].
        inner = dense_add(
            dense_mul(q, dense_derivative(result[-1])),
            dense_mul(dense_add(qlog, dense_scale(qprime, -k)), result[-1]),
        )
        result.append(dense_scale(inner, Fraction(r * r, k + 1)))
    return result


################################################################
def sparse_product(a: Sparse, b: Sparse) -> Sparse:
    """Multiply sparse rational polynomials without dense-method operations."""
    result: Sparse = {}
    for i, x in a.items():
        for j, y in b.items():
            exponent = i + j
            result[exponent] = result.get(exponent, Fraction(0)) + x * y
    return {e: x for e, x in result.items() if x}


################################################################
def linear_power(j: int, exponent: int) -> Sparse:
    """Expand (1-j*z)^exponent directly by the integer binomial formula."""
    return {e: Fraction(comb(exponent, e) * (-j) ** e) for e in range(exponent + 1)}


################################################################
def shifted_kernel(r: int, b: int, jmax: int, k: int) -> list[Sparse]:
    """Method B kernel: coefficients in u after Q_B(z)^k clearing.

    The product is Q_B(z)^k * f_J(z+r^2*u)/f_J(z), truncated at u^k.
    Each factor's coefficients are evaluated directly using rising
    factorials, without the logarithmic differential recurrence.
    """
    series: list[Sparse] = [{0: Fraction(1)}] + [{} for _ in range(k)]
    for j in range(1, b + 1):
        if j > jmax:
            factor = [linear_power(j, k)]
        else:
            factor = []
            for ell in range(k + 1):
                rising = Fraction(1)
                for v in range(ell):
                    rising *= Fraction(1, r) + v
                scalar = rising * (r * r * j) ** ell / factorial(ell)
                factor.append(
                    {e: scalar * x for e, x in linear_power(j, k - ell).items()}
                )
        updated: list[Sparse] = [{} for _ in range(k + 1)]
        for a, poly in enumerate(series):
            for ell, other in enumerate(factor):
                if a + ell > k:
                    break
                for e, x in sparse_product(poly, other).items():
                    updated[a + ell][e] = updated[a + ell].get(e, Fraction(0)) + x
        series = [{e: x for e, x in poly.items() if x} for poly in updated]
    return series


################################################################
def extract_shifted(r: int, p: Dense, k: int, kernel: list[Sparse]) -> Sparse:
    """Multiply by P(z+r^2*u) and extract the coefficient of u^k."""
    result: Sparse = {}
    for exponent, coefficient in enumerate(p):
        if not coefficient:
            continue
        for v in range(min(exponent, k) + 1):
            scalar = coefficient * comb(exponent, v) * r ** (2 * v)
            for e, x in kernel[k - v].items():
                target = exponent - v + e
                result[target] = result.get(target, Fraction(0)) + scalar * x
    return {e: x for e, x in result.items() if x}


################################################################
def canonical(a: Dense | Sparse) -> tuple[Fraction, ...]:
    """Convert outputs only at the comparison boundary."""
    if isinstance(a, tuple):
        return a
    if not a:
        return ()
    return tuple(a.get(e, Fraction(0)) for e in range(max(a) + 1))


################################################################
def evaluate(a: Dense, z: Fraction) -> Fraction:
    """Evaluate a dense polynomial by Horner's rule."""
    value = Fraction(0)
    for coefficient in reversed(a):
        value = value * z + coefficient
    return value


################################################################
def matrix_rank(rows: list[list[Fraction]]) -> int:
    """Compute rational matrix rank by exact row elimination."""
    if not rows:
        return 0
    a = [row[:] for row in rows]
    rank = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][column]
        a[rank] = [entry / scale for entry in a[rank]]
        for i in range(rank + 1, len(a)):
            if a[i][column]:
                scale = a[i][column]
                a[i] = [x - scale * y for x, y in zip(a[i], a[rank], strict=True)]
        rank += 1
        if rank == len(a):
            break
    return rank


################################################################
def verify(smoke: bool = False) -> dict[str, object]:
    """Run the exact finite grids and return a deterministic certificate."""
    if not __debug__:
        raise RuntimeError("Run without -O: this verifier requires active assertions")
    r_values = [2, 4] if smoke else [2, 3, 4, 6]
    b_values = [1, 3] if smoke else list(range(1, 7))
    degree_max = 2 if smoke else 4
    derivative_max = 3 if smoke else 6
    digest = hashlib.sha256()
    counts = {
        "monomial_cases": 0,
        "zero_cases": 0,
        "signed_cases": 0,
        "j_zero_cases": 0,
        "derivative_exceeds_input_degree": 0,
        "composite_r_cases": 0,
        "degree_bound_equalities": 0,
    }
    max_coefficient_bits = 0
    sample_cases: list[dict[str, object]] = []

    for r in r_values:
        for b in b_values:
            for jmax in range(b + 1):
                kernels = [
                    shifted_kernel(r, b, jmax, k) for k in range(derivative_max + 1)
                ]
                inputs: list[tuple[str, Dense]] = [
                    ("monomial", trim([0] * e + [1])) for e in range(degree_max + 1)
                ]
                inputs += [("zero", ()), ("signed", trim([3, -2, 0, 5, -1]))]
                for kind, p in inputs:
                    by_recurrence = recurrence_polynomials(
                        r, b, jmax, p, derivative_max
                    )
                    for k, first in enumerate(by_recurrence):
                        second = canonical(extract_shifted(r, p, k, kernels[k]))
                        assert first == second, (
                            "method disagreement",
                            r,
                            b,
                            jmax,
                            p,
                            k,
                        )
                        assert all(x.denominator == 1 for x in first), (
                            "nonintegral",
                            r,
                            b,
                            jmax,
                            p,
                            k,
                        )
                        if p:
                            degree_bound = len(p) - 1 + k * (b - 1)
                            assert len(first) - 1 <= degree_bound, (
                                "degree excess",
                                r,
                                b,
                                jmax,
                                p,
                                k,
                            )
                            counts["degree_bound_equalities"] += int(
                                len(first) - 1 == degree_bound
                            )
                            counts["derivative_exceeds_input_degree"] += int(
                                k > len(p) - 1
                            )
                        counts[f"{kind}_cases"] += 1
                        counts["j_zero_cases"] += int(jmax == 0)
                        counts["composite_r_cases"] += int(r in (4, 6))
                        coeffs = [x.numerator for x in first]
                        max_coefficient_bits = max(
                            max_coefficient_bits,
                            *(abs(x).bit_length() for x in coeffs),
                            0,
                        )
                        digest.update(
                            json.dumps(
                                [r, b, jmax, kind, len(p) - 1, k, coeffs],
                                separators=(",", ":"),
                            ).encode()
                        )
                        if (r, b, jmax, kind, k) in (
                            (2, 3, 1, "signed", 3),
                            (6, 6, 6, "signed", 6),
                        ):
                            sample_cases.append(
                                {
                                    "r": r,
                                    "B": b,
                                    "J": jmax,
                                    "P": [int(x) for x in p],
                                    "k": k,
                                    "coefficients_low_to_high": coeffs,
                                }
                            )

    # Exact rank regressions: all nonempty active subsets of three/four
    # prescribed columns, including removal of one or more zero columns.
    # The chosen finite points are checked; no uniform rank claim is inferred.
    rank_cases: list[dict[str, object]] = []
    templates = [(2, [0, 1, 3]), (4, [0, 2, 5])]
    if not smoke:
        templates.append((6, [0, 1, 3, 6]))
    for r, indices in templates:
        b = indices[-1]
        n = 8 * r * r * b + 1  # Strictly greater than 4T.
        for mask in range(1, 1 << len(indices)):
            active = [i for i in range(len(indices)) if mask & (1 << i)]
            kmax = len(active) + 1
            columns = []
            for i in active:
                p = trim([0] * (i % 3) + [1])
                polynomials = recurrence_polynomials(r, b, indices[i], p, kmax)
                values = []
                for k in range(kmax + 1):
                    second = canonical(
                        extract_shifted(r, p, k, shifted_kernel(r, b, indices[i], k))
                    )
                    assert polynomials[k] == second, (
                        "rank input disagreement",
                        r,
                        indices,
                        mask,
                        k,
                    )
                    values.append(evaluate(polynomials[k], Fraction(1, n)))
                columns.append(values)
            rows = [list(row) for row in zip(*columns, strict=True)]
            rank = matrix_rank(rows)
            assert rank == len(active), ("rank regression", r, indices, mask, n, rank)
            rank_cases.append(
                {
                    "r": r,
                    "indices": indices,
                    "active_mask": mask,
                    "n": n,
                    "highest_row": kmax,
                    "rank": rank,
                }
            )

    # Deliberately weaken two indispensable normalizations. These controls
    # must fail, showing that the verifier observes the relevant uncertainty.
    first_hasse = recurrence_polynomials(2, 1, 1, trim([1]), 1)[1]
    no_r_scaling = dense_scale(first_hasse, Fraction(1, 4))
    assert no_r_scaling == (Fraction(1, 2),)
    q = recurrence_polynomials(2, 1, 1, trim([1]), 2)[2]
    weaker_r_scaling = dense_scale(q, Fraction(1, 4))
    assert any(x.denominator != 1 for x in weaker_r_scaling)
    q = recurrence_polynomials(2, 3, 1, trim([1]), 1)[1]
    shortened_denominator = 7 * evaluate(q, Fraction(1, 7))
    correct_denominator = 7**2 * evaluate(q, Fraction(1, 7))
    assert shortened_denominator.denominator != 1
    assert correct_denominator.denominator == 1
    changed = list(q)
    changed[0] += 1
    independent = canonical(
        extract_shifted(2, trim([1]), 1, shifted_kernel(2, 3, 1, 1))
    )
    assert tuple(changed) != independent

    return {
        "schema": "D3-pade-hasse-verification-v1",
        "profile": "smoke" if smoke else "full",
        "scope": (
            "Finite exact identities and rank regressions only; not "
            "a general analytic proof or a search for Brocard solutions."
        ),
        "methods": [
            "Dense rational differential recurrence for normalized derivatives.",
            (
                "Independent sparse shifted-binomial coefficient "
                "extraction with a second variable."
            ),
        ],
        "parameters": {
            "r": r_values,
            "B": b_values,
            "J": "every integer 0 through B",
            "monomial_degrees": [0, degree_max],
            "derivative_orders": [0, derivative_max],
            "additional_inputs": [[], [3, -2, 0, 5, -1]],
        },
        "counts": counts,
        "coefficient_comparison_sha256": digest.hexdigest(),
        "largest_coefficient_bit_length": max_coefficient_bits,
        "all_coefficients_integral": True,
        "all_degree_bounds_satisfied": True,
        "all_two_method_comparisons_equal": True,
        "rank_case_count": len(rank_cases),
        "rank_cases": rank_cases,
        "corruption_controls": {
            "omit_r_scaling": {
                "r": 2,
                "B": 1,
                "J": 1,
                "P": [1],
                "k": 1,
                "nonintegral_coefficients": [str(x) for x in no_r_scaling],
                "rejected": True,
            },
            "replace_r_2k_by_r_k": {
                "r": 2,
                "B": 1,
                "J": 1,
                "P": [1],
                "k": 2,
                "nonintegral_coefficients": [str(x) for x in weaker_r_scaling],
                "rejected": True,
            },
            "lower_degree_exponent_from_two_to_one": {
                "r": 2,
                "B": 3,
                "J": 1,
                "P": [1],
                "k": 1,
                "n": 7,
                "shortened_value": str(shortened_denominator),
                "correct_value": str(correct_denominator),
                "rejected": True,
            },
            "increment_one_coefficient": {"rejected": True},
        },
        "sample_cases": sample_cases,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write or verify a deterministic JSON certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--smoke", action="store_true", help="Use the smaller first-test grid"
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--output", type=Path)
    group.add_argument("--check", type=Path)
    args = parser.parse_args()
    report = verify(args.smoke)
    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload)
    elif args.check is not None:
        assert args.check.read_text() == payload, (
            "Certificate does not reproduce byte for byte"
        )
    else:
        print(payload, end="")
    if args.output is not None or args.check is not None:
        print(
            json.dumps(
                {
                    "profile": report["profile"],
                    "counts": report["counts"],
                    "rank_case_count": report["rank_case_count"],
                    "certificate": str(args.output or args.check),
                    "result": "passed",
                },
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
