#!/usr/bin/env python3
"""Exact certificates for three-function factorial Padé approximants.

The primary method solves the Taylor equations using the differential equation
2 Q_J f_J' + Q_J' f_J = 0.  It then constructs the polynomial
M = 8 Q_B**2 W(P_0, P_1 f_A, P_2 f_B)/(f_A f_B).
The separate pade_verify.py uses binomial convolution, not this recurrence.
Only Python's standard library is required.  Coefficients are ascending.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm
from pathlib import Path
from typing import TypedDict

Poly = list[int]


class ReciprocalCertificate(TypedDict):
    """Integer prefix and positive-coefficient proof of the remaining tail."""

    tail_from: int
    shifted_coefficients: list[int]
    prefix_start: int
    prefix_stop_exclusive: int
    exceptional_n: list[int]


class PadeRecord(TypedDict):
    """All exact data needed to check one Padé approximant independently."""

    indices: list[int]
    degree: int
    nullity: int
    polynomials: list[Poly]
    coefficient_height: int
    height_bits: int
    form_order: int
    numerator: Poly
    origin_order: int
    residual_primitive: Poly
    residual_degree: int
    degree_bound: int
    reciprocal_certificate: ReciprocalCertificate


class ParameterRange(TypedDict):
    """The complete finite grid represented in a dataset."""

    indices: str
    max_index: int
    degree_min: int
    degree_max: int


class PadeDataset(TypedDict):
    """A complete grid of exact Padé certificates."""

    schema: str
    coefficient_order: str
    arithmetic: str
    parameter_range: ParameterRange
    configurations: int
    exceptional_reciprocal_count: int
    records: list[PadeRecord]


def trim(poly: Sequence[int]) -> Poly:
    """Remove trailing zero coefficients, preserving a canonical zero."""
    result = list(poly)
    while len(result) > 1 and not result[-1]:
        result.pop()
    return result or [0]


def add(left: Sequence[int], right: Sequence[int]) -> Poly:
    """Add integer polynomials."""
    result = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += value
    return trim(result)


def scale(poly: Sequence[int], scalar: int) -> Poly:
    """Multiply an integer polynomial by a scalar."""
    return trim([scalar * value for value in poly])


def mul(left: Sequence[int], right: Sequence[int]) -> Poly:
    """Multiply integer polynomials by exact convolution."""
    result = [0] * (len(left) + len(right) - 1)
    for i, first in enumerate(left):
        for j, second in enumerate(right):
            result[i + j] += first * second
    return trim(result)


def derivative(poly: Sequence[int]) -> Poly:
    """Differentiate an integer polynomial."""
    return trim([i * poly[i] for i in range(1, len(poly))])


def exact_quotient(numerator: Sequence[int], denominator: Sequence[int]) -> Poly:
    """Divide integer polynomials, rejecting any nonintegral or nonexact result."""
    remainder = trim(numerator)
    denominator = trim(denominator)
    if denominator == [0]:
        raise ZeroDivisionError("zero polynomial denominator")
    quotient = [0] * max(1, len(remainder) - len(denominator) + 1)
    while remainder != [0] and len(remainder) >= len(denominator):
        scalar, residue = divmod(remainder[-1], denominator[-1])
        if residue:
            raise ArithmeticError("nonintegral polynomial division")
        power = len(remainder) - len(denominator)
        quotient[power] = scalar
        for i, value in enumerate(denominator):
            remainder[i + power] -= scalar * value
        remainder = trim(remainder)
    if remainder != [0]:
        raise ArithmeticError("nonzero polynomial remainder")
    return trim(quotient)


def evaluate(poly: Sequence[int], point: Fraction | int) -> Fraction:
    """Evaluate an integer polynomial with rational Horner arithmetic."""
    result = Fraction(0)
    for coefficient in reversed(poly):
        result = result * point + coefficient
    return result


def q_polynomial(index: int) -> Poly:
    """Return Q_index = product(1-j*z), 1 <= j <= index."""
    if index < 0:
        raise ValueError("a function index must be nonnegative")
    result = [1]
    for j in range(1, index + 1):
        result = mul(result, [1, -j])
    return result


def taylor_coefficients(index: int, order: int) -> list[Fraction]:
    """Compute f_index coefficients from 2 Q f' + Q' f = 0."""
    if order < 0:
        raise ValueError("a Taylor order must be nonnegative")
    q = q_polynomial(index)
    coefficients = [Fraction(1)]
    for n in range(1, order + 1):
        total = sum(
            (2 * n - k) * q[k] * coefficients[n - k]
            for k in range(1, min(n, index) + 1)
        )
        coefficients.append(-Fraction(total, 2 * n))
    return coefficients


def nullspace(matrix: Sequence[Sequence[Fraction]]) -> list[list[Fraction]]:
    """Return a deterministic rational nullspace basis by reduced elimination."""
    if not matrix or not matrix[0]:
        raise ValueError("the matrix must have a nonempty row")
    rows = [list(row) for row in matrix]
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("ragged matrix")
    pivots: list[int] = []
    for col in range(width):
        row = len(pivots)
        candidate = next((i for i in range(row, len(rows)) if rows[i][col]), None)
        if candidate is None:
            continue
        rows[row], rows[candidate] = rows[candidate], rows[row]
        factor = rows[row][col]
        rows[row] = [value / factor for value in rows[row]]
        for i in range(len(rows)):
            if i != row and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [
                    a - factor * b for a, b in zip(rows[i], rows[row], strict=True)
                ]
        pivots.append(col)
        if len(pivots) == len(rows):
            break
    basis = []
    for free in (col for col in range(width) if col not in pivots):
        vector = [Fraction(0)] * width
        vector[free] = Fraction(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rows[row][free]
        basis.append(vector)
    return basis


def primitive(vector: Sequence[Fraction | int]) -> list[int]:
    """Clear denominators and content; make the first nonzero entry positive."""
    fractions = [Fraction(value) for value in vector]
    denominator = lcm(*(value.denominator for value in fractions))
    integers = [int(value * denominator) for value in fractions]
    content = gcd(*integers)
    if not content:
        raise ValueError("a zero vector has no primitive normalization")
    if next(value for value in integers if value) < 0:
        content = -content
    return [value // content for value in integers]


def pade_triple(first: int, last: int, degree: int) -> tuple[list[Poly], int]:
    """Find a primitive Padé triple of order at least 3*degree+2.

    If the nullspace has dimension greater than one, a deterministic small
    combination is selected with all three polynomials nonzero, when possible.
    A missing block is reported as an error, never counted as a determinant.
    """
    if not 0 < first < last or degree < 0:
        raise ValueError("require 0 < first < last and degree >= 0")
    count = 3 * (degree + 1)
    series = [taylor_coefficients(index, count) for index in (0, first, last)]
    matrix = [
        [
            series[block][row - power] if row >= power else Fraction(0)
            for block in range(3)
            for power in range(degree + 1)
        ]
        for row in range(count - 1)
    ]
    basis = nullspace(matrix)
    for choice in range(1, 3 * len(basis) + 2):
        vector = [
            sum((choice**j * item[i] for j, item in enumerate(basis)), Fraction(0))
            for i in range(count)
        ]
        if all(
            any(vector[b * (degree + 1) : (b + 1) * (degree + 1)]) for b in range(3)
        ):
            values = primitive(vector)
            return [
                trim(values[b * (degree + 1) : (b + 1) * (degree + 1)])
                for b in range(3)
            ], len(basis)
    raise ArithmeticError("the maximal-order nullspace has a zero block")


def cleared_rows(
    indices: Sequence[int], polynomials: Sequence[Poly]
) -> list[list[Poly]]:
    """Return rows C_0,C_1,C_2 in the cleared derivative matrix."""
    if len(indices) != 3 or len(polynomials) != 3:
        raise ValueError("the determinant requires three functions")
    q = q_polynomial(max(indices))
    q_prime = derivative(q)
    rows = [[trim(poly) for poly in polynomials]]
    h = [
        scale(mul(exact_quotient(q, q_polynomial(j)), derivative(q_polynomial(j))), -1)
        for j in indices
    ]
    for order in range(2):
        rows.append(
            [
                add(
                    scale(mul(q, derivative(poly)), 2),
                    mul(add(hj, scale(q_prime, -2 * order)), poly),
                )
                for poly, hj in zip(rows[-1], h, strict=True)
            ]
        )
    return rows


def determinant_three(matrix: Sequence[Sequence[Poly]]) -> Poly:
    """Compute a 3-by-3 polynomial determinant by the six Leibniz terms."""
    result = [0]
    for sign, permutation in (
        (1, (0, 1, 2)),
        (1, (1, 2, 0)),
        (1, (2, 0, 1)),
        (-1, (2, 1, 0)),
        (-1, (1, 0, 2)),
        (-1, (0, 2, 1)),
    ):
        term = mul(
            mul(matrix[0][permutation[0]], matrix[1][permutation[1]]),
            matrix[2][permutation[2]],
        )
        result = add(result, scale(term, sign))
    return result


def determinant_numerator(first: int, last: int, polynomials: Sequence[Poly]) -> Poly:
    """Return the integral polynomial M = 8 Q_B**2 W/(f_A f_B)."""
    rows = cleared_rows((0, first, last), polynomials)
    return exact_quotient(determinant_three(rows), q_polynomial(last))


def shift(poly: Sequence[int], center: int) -> Poly:
    """Return the coefficients of poly(center+x)."""
    result = [0] * len(poly)
    for power, value in enumerate(poly):
        for k in range(power + 1):
            result[k] += value * comb(power, k) * center ** (power - k)
    return trim(result)


def reciprocal_certificate(poly: Sequence[int], last: int) -> ReciprocalCertificate:
    """Certify all reciprocal integer roots beyond the last pole.

    For H with H(0) != 0, reverse its coefficients to form G(n)=n^e H(1/n).
    Find a shifted-positive coefficient certificate for the whole integer tail.
    Exhaustively evaluate the preceding finite interval, with an explicit cap.
    """
    poly = trim(poly)
    if not poly[0]:
        raise ValueError("remove the zero at the origin first")
    reverse = list(reversed(poly))
    if reverse[-1] < 0:
        reverse = scale(reverse, -1)

    def positive(center: int) -> bool:
        shifted = shift(reverse, center)
        return shifted[0] > 0 and all(value >= 0 for value in shifted)

    lower = last + 1
    upper = lower
    while not positive(upper):
        upper *= 2
    while lower < upper:
        middle = (lower + upper) // 2
        if positive(middle):
            upper = middle
        else:
            lower = middle + 1
    cutoff = lower
    if cutoff - last > 100_000:
        raise ArithmeticError("finite prefix exceeds the explicit computation cap")
    exceptions = [n for n in range(last + 1, cutoff) if evaluate(reverse, n) == 0]
    return {
        "tail_from": cutoff,
        "shifted_coefficients": shift(reverse, cutoff),
        "prefix_start": last + 1,
        "prefix_stop_exclusive": cutoff,
        "exceptional_n": exceptions,
    }


def make_record(first: int, last: int, degree: int) -> PadeRecord:
    """Construct one maximal-order triple and its exact local certificate."""
    polynomials, dimension = pade_triple(first, last, degree)
    numerator = determinant_numerator(first, last, polynomials)
    if numerator == [0]:
        raise ArithmeticError("unexpected identically zero determinant")
    valuation = next(i for i, value in enumerate(numerator) if value)
    residual = primitive(numerator[valuation:])
    order_bound = 4 * degree + 2 * last
    series = [taylor_coefficients(j, order_bound) for j in (0, first, last)]
    form = [
        sum(
            (
                coefficient * series[b][n - k]
                for b, poly in enumerate(polynomials)
                for k, coefficient in enumerate(poly)
                if k <= n
            ),
            Fraction(0),
        )
        for n in range(order_bound + 1)
    ]
    order = next(n for n, value in enumerate(form) if value)
    if (
        order < 3 * degree + 2
        or valuation < order - 2
        or len(residual) - 1 > 2 * last - 3
    ):
        raise ArithmeticError("the determinant degree/order bound failed")
    height = max(abs(value) for poly in polynomials for value in poly)
    return {
        "indices": [0, first, last],
        "degree": degree,
        "nullity": dimension,
        "polynomials": polynomials,
        "coefficient_height": height,
        "height_bits": height.bit_length(),
        "form_order": order,
        "numerator": numerator,
        "origin_order": valuation,
        "residual_primitive": residual,
        "residual_degree": len(residual) - 1,
        "degree_bound": 2 * last - 3,
        "reciprocal_certificate": reciprocal_certificate(residual, last),
    }


def build_dataset(max_index: int = 9, max_degree: int = 6) -> PadeDataset:
    """Build the stated finite odd-index scan; retain every exact certificate."""
    if max_index < 3 or max_degree < 0:
        raise ValueError("a nonempty scan requires max_index >= 3 and max_degree >= 0")
    records = [
        make_record(a, b, d)
        for a, b in combinations(range(1, max_index + 1, 2), 2)
        for d in range(max_degree + 1)
    ]
    return {
        "schema": "brocard-d3-pade-v1",
        "coefficient_order": "ascending",
        "arithmetic": "integer and Fraction, standard library",
        "parameter_range": {
            "indices": "0 < A < B <= max_index; A and B odd",
            "max_index": max_index,
            "degree_min": 0,
            "degree_max": max_degree,
        },
        "configurations": len(records),
        "exceptional_reciprocal_count": sum(
            len(record["reciprocal_certificate"]["exceptional_n"]) for record in records
        ),
        "records": records,
    }


class DegreeOneRecord(TypedDict):
    """Exact sign certificate for one degree-one factorial-product basis."""

    index: int
    numerator: Poly
    residual_primitive: Poly
    reciprocal_certificate: ReciprocalCertificate
    at_previous_reciprocal: str


class DegreeOneDataset(TypedDict):
    """The small-index polynomial positivity certificates."""

    schema: str
    identity: str
    records: list[DegreeOneRecord]


def degree_one_dataset() -> DegreeOneDataset:
    """Generate the numerator 16*Q_J**4*W(1,z,f_J,z*f_J)/f_J**2."""
    records: list[DegreeOneRecord] = []
    for index in range(3, 12):
        q = q_polynomial(index)
        q_prime = derivative(q)
        rows = [[1]]
        for order in range(3):
            rows.append(
                add(
                    scale(mul(q, derivative(rows[-1])), 2),
                    scale(mul(q_prime, rows[-1]), -(2 * order + 1)),
                )
            )
        raw = add(scale(mul(rows[2], rows[2]), 3), scale(mul(rows[1], rows[3]), -2))
        h = primitive(raw)
        certificate = reciprocal_certificate(h, index)
        records.append(
            {
                "index": index,
                "numerator": raw,
                "residual_primitive": h,
                "reciprocal_certificate": certificate,
                "at_previous_reciprocal": str(
                    evaluate(h, Fraction(1, certificate["tail_from"] - 1))
                ),
            }
        )
    return {
        "schema": "brocard-d3-degree-one-v1",
        "identity": "numerator = 16*Q_J^4*W(1,z,f_J,z*f_J)/f_J^2",
        "records": records,
    }


def main() -> None:
    """Generate one certificate or a complete reproducible finite dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int)
    parser.add_argument("--last", type=int)
    parser.add_argument("--degree", type=int, default=3)
    parser.add_argument("--max-index", type=int, default=9)
    parser.add_argument("--max-degree", type=int, default=6)
    parser.add_argument("--degree-one", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if (args.first is None) != (args.last is None):
        parser.error("--first and --last must be supplied together")
    result: PadeRecord | PadeDataset | DegreeOneDataset
    if args.degree_one:
        if args.first is not None:
            parser.error("--degree-one cannot be combined with --first/--last")
        result = degree_one_dataset()
        configurations = len(result["records"])
    elif args.first is not None:
        result = make_record(args.first, args.last, args.degree)
        configurations = 1
    else:
        result = build_dataset(args.max_index, args.max_degree)
        configurations = result["configurations"]
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        print(encoded, end="")
    else:
        args.output.write_text(encoded, encoding="utf-8")
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "configurations": configurations,
                }
            )
        )


if __name__ == "__main__":
    main()
