#!/usr/bin/env python3
"""Independent exact Wronskian evaluation by rational Taylor convolution.

For f_J(z) = product_{j=1}^J (1-j*z)^(-1/2), a column (J, k)
means z^k*f_J(z).  Rows are derivatives of orders 0, ..., N-1;
columns keep the order supplied by the caller.  The returned value is

    W(z^k*f_J : (J,k) in columns)(a) / product_columns f_J(a).

The calculation expands every factor with the binomial theorem and uses
Fraction Gaussian elimination.  It deliberately does not use a differential
recurrence or the denominator-clearing polynomial determinant, so it can
cross-check those separate methods.  All arithmetic is exact, with no
third-party dependencies.  A point at a pole is rejected.  At other rational
points the normalized analytic germ is well defined, including when a real
choice of f_J is unavailable; the interval [0, 1/max(J)) has positive real f_J.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable, Sequence
from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import comb, factorial, gcd, prod
from pathlib import Path
from typing import Any, cast

Column = tuple[int, int]


def rational_determinant(matrix: Sequence[Sequence[Fraction | int]]) -> Fraction:
    """Return an exact determinant, using row-pivoted Gaussian elimination.

    The empty determinant is 1.  A non-square input raises ValueError.
    Input rows are copied and are never mutated.
    """
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("a determinant requires a square matrix")
    rows = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if rows[row][column]), None
        )
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != column:
            rows[column], rows[pivot_row] = rows[pivot_row], rows[column]
            result = -result
        pivot = rows[column][column]
        result *= pivot
        for row in range(column + 1, size):
            if not rows[row][column]:
                continue
            multiplier = rows[row][column] / pivot
            rows[row][column] = Fraction(0)
            for entry in range(column + 1, size):
                rows[row][entry] -= multiplier * rows[column][entry]
    return result


def convolve(
    left: Sequence[Fraction | int],
    right: Sequence[Fraction | int],
    order: int,
) -> list[Fraction]:
    """Multiply Taylor coefficient lists, retaining degrees 0 through order."""
    if order < 0:
        raise ValueError("Taylor order must be nonnegative")
    result = [Fraction(0) for _ in range(order + 1)]
    for i, first in enumerate(left[: order + 1]):
        if first:
            for j, second in enumerate(right[: order + 1 - i]):
                result[i + j] += first * second
    return result


def jets(index: int, point: Fraction | int, order: int) -> list[Fraction]:
    """Taylor coefficients of f_index(point+t)/f_index(point).

    Each factor is expanded directly as
    (1-u*t)^(-1/2) = sum_r binom(2*r,r)*u^r*t^r/4^r,
    with u = j/(1-j*point).  Coefficients are not derivatives:
    multiply coefficient r by r! to obtain the r-th derivative.
    """
    if index < 0 or order < 0:
        raise ValueError("index and Taylor order must be nonnegative")
    point = Fraction(point)
    result = [Fraction(1)] + [Fraction(0) for _ in range(order)]
    for j in range(1, index + 1):
        denominator = 1 - j * point
        if not denominator:
            raise ValueError(f"point {point} is the pole 1/{j}")
        parameter = Fraction(j) / denominator
        factor = [
            Fraction(comb(2 * r, r), 4**r) * parameter**r for r in range(order + 1)
        ]
        result = convolve(result, factor, order)
    return result


def block_columns(indices: Iterable[int], degree: int) -> list[Column]:
    """Expand each block J as (J,0), ..., (J,degree), preserving block order."""
    if degree < 0:
        raise ValueError("polynomial degree must be nonnegative")
    indices = list(indices)
    if any(index < 0 for index in indices):
        raise ValueError("block indices must be nonnegative")
    return [(index, power) for index in indices for power in range(degree + 1)]


def wronskian_matrix(
    columns: Sequence[Column], point: Fraction | int = 0
) -> list[list[Fraction]]:
    """Derivative matrix after dividing each column by its f_J(point)."""
    point = Fraction(point)
    size = len(columns)
    if not size:
        return []
    if any(index < 0 or power < 0 for index, power in columns):
        raise ValueError("indices and monomial powers must be nonnegative")
    cache = {index: jets(index, point, size - 1) for index, _ in columns}
    scaled_columns = []
    for index, power in columns:
        monomial = [
            Fraction(comb(power, r)) * point ** (power - r)
            for r in range(min(power, size - 1) + 1)
        ]
        coefficients = convolve(monomial, cache[index], size - 1)
        scaled_columns.append(
            [factorial(r) * coefficient for r, coefficient in enumerate(coefficients)]
        )
    return [[column[r] for column in scaled_columns] for r in range(size)]


def normalized_wronskian(
    columns: Sequence[Column], point: Fraction | int = 0
) -> Fraction:
    """Evaluate W/product_columns(f_J) by independent exact Taylor jets."""
    return rational_determinant(wronskian_matrix(columns, point))


def polynomial_jets(
    coefficients: Sequence[Fraction | int], point: Fraction | int, order: int
) -> list[Fraction]:
    """Taylor coefficients of P(point+t), with P supplied in ascending order."""
    if order < 0:
        raise ValueError("Taylor order must be nonnegative")
    point = Fraction(point)
    return [
        sum(
            (
                Fraction(coefficients[k]) * comb(k, r) * point ** (k - r)
                for k in range(r, len(coefficients))
            ),
            Fraction(0),
        )
        for r in range(order + 1)
    ]


def normalized_form_wronskian(
    indices: Sequence[int],
    polynomials: Sequence[Sequence[Fraction | int]],
    point: Fraction | int = 0,
) -> Fraction:
    """Return W(P_i*f_Ji)(point)/product_i(f_Ji(point)).

    The i-th polynomial is supplied by its ascending coefficient list.
    This is the Wronskian of the selected forms themselves: its dimension
    is the number of forms, independent of their polynomial degrees.
    Taylor multiplication implements Leibniz's rule without using the
    denominator-clearing recurrence.
    """
    if len(indices) != len(polynomials):
        raise ValueError("each index requires exactly one polynomial")
    size = len(indices)
    if not size:
        return Fraction(1)
    scaled_columns = []
    for index, coefficients in zip(indices, polynomials, strict=True):
        coefficients_at_point = convolve(
            polynomial_jets(coefficients, point, size - 1),
            jets(index, point, size - 1),
            size - 1,
        )
        scaled_columns.append(
            [
                factorial(r) * coefficient
                for r, coefficient in enumerate(coefficients_at_point)
            ]
        )
    matrix = [[column[r] for column in scaled_columns] for r in range(size)]
    return rational_determinant(matrix)


def pade_taylor_coefficients(
    indices: Sequence[int],
    polynomials: Sequence[Sequence[Fraction | int]],
    order: int,
) -> list[Fraction]:
    """Taylor coefficients at zero of the sum sum_i P_i(z)*f_Ji(z).

    All f_J(0)=1, so ordinary exact rational convolution suffices.  This
    independently checks an asserted Padé vanishing order at the origin.
    """
    if len(indices) != len(polynomials):
        raise ValueError("each index requires exactly one polynomial")
    if order < 0:
        raise ValueError("Taylor order must be nonnegative")
    result = [Fraction(0) for _ in range(order + 1)]
    for index, coefficients in zip(indices, polynomials, strict=True):
        term = convolve(coefficients, jets(index, 0, order), order)
        result = [left + right for left, right in zip(result, term, strict=True)]
    return result


def evaluate_polynomial(
    coefficients: Sequence[Fraction | int], point: Fraction | int
) -> Fraction:
    """Horner evaluation of ascending polynomial coefficients."""
    point = Fraction(point)
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def verify_cleared_form_polynomial(
    indices: Sequence[int],
    polynomials: Sequence[Sequence[Fraction | int]],
    cleared_coefficients: Sequence[Fraction | int],
) -> dict[str, Any]:
    """Check M = 8*Q_B^2*W(P_i*f_Ji)/product(f_Ji) at D+1 points.

    This targets indices [0,A,B], 0<A<B, and the degree bound
    D=3*d+2*B-3.  It checks all integer points 0,-1,...,-D, none of
    which is a pole.  Combined with the separately proved polynomial
    degree bound, D+1 matching values certify the polynomial identity.
    It does not derive that analytic degree bound or assume the input
    polynomial has the asserted degree: the latter is checked here.
    """
    if len(indices) != 3 or not (indices[0] == 0 < indices[1] < indices[2]):
        raise ValueError("this certificate requires indices [0,A,B], 0<A<B")
    if len(polynomials) != 3:
        raise ValueError("this certificate requires three polynomial forms")
    degree = max((len(coefficients) - 1 for coefficients in polynomials), default=0)
    degree = max(0, degree)
    bound = 3 * degree + 2 * indices[2] - 3
    actual_degree = next(
        (
            k
            for k in range(len(cleared_coefficients) - 1, -1, -1)
            if cleared_coefficients[k]
        ),
        -1,
    )
    if actual_degree > bound:
        raise AssertionError(
            f"claimed polynomial degree {actual_degree} exceeds {bound}"
        )
    for offset in range(bound + 1):
        point = Fraction(-offset)
        denominator_product = Fraction(1)
        for j in range(1, indices[2] + 1):
            denominator_product *= 1 - j * point
        independent = (
            8
            * denominator_product**2
            * normalized_form_wronskian(indices, polynomials, point)
        )
        claimed = evaluate_polynomial(cleared_coefficients, point)
        if independent != claimed:
            raise AssertionError(
                f"cleared Wronskian mismatch at {point}: "
                f"computed {independent}, claimed {claimed}"
            )
    return {
        "status": "passed",
        "degree_bound": bound,
        "claimed_polynomial_degree": actual_degree,
        "independent_identity_points": bound + 1,
        "points": f"0,-1,...,-{bound}",
        "method": "exact Taylor convolution, with no clearing recurrence",
    }


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def _integer_coefficients(coefficients: object, description: str) -> list[int]:
    if not isinstance(coefficients, list) or not coefficients:
        raise AssertionError(f"{description}: empty or missing")
    _require(
        all(type(coefficient) is int for coefficient in coefficients),
        f"{description}: coefficients must be integers",
    )
    _require(coefficients[-1] != 0, f"{description}: trailing zero coefficient")
    return cast(list[int], coefficients)


def verify_dataset(dataset: dict[str, Any]) -> dict[str, Any]:
    """Independently verify every record in the version-1 Padé certificate grid.

    This function imports no code from the certificate generator.  It checks
    all 70 configurations, their exact Padé orders and one-dimensional
    nullspaces, and the cleared identity at 3*d+3*(B-1)+1 points.  The latter
    uses the generic degree bound before cancellation by Q_B, so it does not
    rely on the sharper reduced degree bound to identify the polynomial.

    The nonvanishing conclusion for all integers n>B follows from a verified
    positive polynomial in n-tail_from and exhaustive checking of the finite
    prefix.  It is not inferred from sampling n.
    """
    _require(isinstance(dataset, dict), "dataset must be an object")
    _require(
        dataset.get("schema") == "brocard-d3-pade-v1", "unsupported dataset schema"
    )
    _require(
        dataset.get("coefficient_order") == "ascending", "unexpected coefficient order"
    )
    parameter_range = dataset.get("parameter_range", {})
    _require(
        parameter_range
        == {
            "indices": "0 < A < B <= max_index; A and B odd",
            "max_index": 9,
            "degree_min": 0,
            "degree_max": 6,
        },
        "version-1 parameter range must specify the complete odd-index grid "
        "through 9 and degrees 0..6",
    )
    expected_keys = {
        (first, last, degree)
        for first, last in combinations(range(1, 10, 2), 2)
        for degree in range(7)
    }
    records = dataset.get("records")
    if not isinstance(records, list):
        raise AssertionError("records must be a list")
    _require(
        len(records) == len(expected_keys) == dataset.get("configurations"),
        "configuration count mismatch",
    )
    seen = set()
    identity_points = 0
    taylor_coefficients = 0
    prefix_evaluations = 0
    exceptions: list[dict[str, Any]] = []
    positive_tail_certificates = 0
    saturated_residual_bounds = 0
    rank_checks = 0
    for record in records:
        indices = record.get("indices")
        degree = record.get("degree")
        _require(
            isinstance(indices, list)
            and len(indices) == 3
            and all(type(index) is int for index in indices)
            and indices[0] == 0
            and type(degree) is int,
            "malformed indices or degree",
        )
        _, first, last = indices
        key = (first, last, degree)
        _require(key in expected_keys, f"unexpected configuration {key}")
        _require(key not in seen, f"duplicate configuration {key}")
        seen.add(key)
        forms = record.get("polynomials")
        _require(
            isinstance(forms, list) and len(forms) == 3, f"{key}: three forms required"
        )
        forms = [
            _integer_coefficients(form, f"{key} form {i}")
            for i, form in enumerate(forms)
        ]
        _require(
            all(len(form) == degree + 1 for form in forms),
            f"{key}: form degree differs from the certified exact degree",
        )
        flattened = [coefficient for form in forms for coefficient in form]
        _require(
            reduce(gcd, flattened, 0) == 1, f"{key}: polynomial triple is not primitive"
        )
        height = max(map(abs, flattened))
        _require(
            record.get("coefficient_height") == height,
            f"{key}: coefficient height mismatch",
        )
        _require(
            record.get("height_bits") == height.bit_length(),
            f"{key}: coefficient bit length mismatch",
        )
        order = 3 * degree + 2
        _require(
            record.get("form_order") == order, f"{key}: unexpected asserted Padé order"
        )
        taylor = pade_taylor_coefficients(indices, forms, order)
        _require(
            all(value == 0 for value in taylor[:order]), f"{key}: Padé vanishing failed"
        )
        _require(taylor[order] != 0, f"{key}: claimed exact Padé order is too small")
        taylor_coefficients += order + 1

        # An (N-1)-square nonzero minor proves row rank N-1.  Choose a
        # column whose coefficient in the verified null vector is nonzero.
        columns = block_columns(indices, degree)
        series = {index: jets(index, 0, order - 1) for index in indices}
        full_matrix = [
            [
                series[index][row - power] if row >= power else Fraction(0)
                for index, power in columns
            ]
            for row in range(order)
        ]
        padded_null_vector = [
            coefficient
            for form in forms
            for coefficient in form + [0] * (degree + 1 - len(form))
        ]
        omitted = next(
            k
            for k in range(len(padded_null_vector) - 1, -1, -1)
            if padded_null_vector[k]
        )
        minor = [
            [value for k, value in enumerate(row) if k != omitted]
            for row in full_matrix
        ]
        _require(
            rational_determinant(minor) != 0,
            f"{key}: unique-nullspace rank check failed",
        )
        _require(record.get("nullity") == 1, f"{key}: nullity metadata mismatch")
        rank_checks += 1

        numerator = _integer_coefficients(record.get("numerator"), f"{key} numerator")
        leading = (
            -first
            * last
            * (last - first)
            * factorial(last) ** 2
            * prod(form[-1] for form in forms)
        )
        _require(
            numerator[-1] == leading,
            f"{key}: leading coefficient disagrees with D3.10",
        )
        generic_bound = 3 * degree + 3 * (last - 1)
        _require(
            len(numerator) - 1 + last <= generic_bound,
            f"{key}: Q_B*M exceeds generic degree bound",
        )
        for offset in range(generic_bound + 1):
            point = Fraction(-offset)
            q_value = Fraction(1)
            for j in range(1, last + 1):
                q_value *= 1 - j * point
            left = q_value * evaluate_polynomial(numerator, point)
            right = 8 * q_value**3 * normalized_form_wronskian(indices, forms, point)
            _require(left == right, f"{key}: cleared identity failed at {point}")
            identity_points += 1
        origin_order = next(k for k, coefficient in enumerate(numerator) if coefficient)
        _require(
            record.get("origin_order") == origin_order == order - 2,
            f"{key}: origin order mismatch",
        )
        unscaled_residual = numerator[origin_order:]
        content = reduce(gcd, unscaled_residual, 0)
        sign = 1 if unscaled_residual[0] > 0 else -1
        expected_residual = [
            sign * coefficient // content for coefficient in unscaled_residual
        ]
        residual = _integer_coefficients(
            record.get("residual_primitive"), f"{key} residual"
        )
        _require(residual == expected_residual, f"{key}: primitive residual mismatch")
        residual_degree = len(residual) - 1
        _require(
            record.get("residual_degree") == residual_degree,
            f"{key}: residual degree mismatch",
        )
        _require(
            record.get("degree_bound") == 2 * last - 3,
            f"{key}: residual degree bound mismatch",
        )
        _require(
            residual_degree == 2 * last - 3, f"{key}: residual degree not saturated"
        )
        saturated_residual_bounds += residual_degree == 2 * last - 3

        certificate = record.get("reciprocal_certificate", {})
        tail_from = certificate.get("tail_from")
        _require(
            type(tail_from) is int and tail_from > last,
            f"{key}: invalid positive-tail start",
        )
        reciprocal = list(reversed(residual))
        shifted = [
            sum(
                reciprocal[k] * comb(k, j) * tail_from ** (k - j)
                for k in range(j, residual_degree + 1)
            )
            for j in range(residual_degree + 1)
        ]
        _require(
            certificate.get("shifted_coefficients") == shifted,
            f"{key}: shifted coefficient mismatch",
        )
        _require(
            shifted[0] > 0 and all(value >= 0 for value in shifted),
            f"{key}: positive-tail certificate failed",
        )
        positive_tail_certificates += 1
        _require(
            certificate.get("prefix_start") == last + 1,
            f"{key}: finite-prefix start mismatch",
        )
        _require(
            certificate.get("prefix_stop_exclusive") == tail_from,
            f"{key}: finite-prefix end mismatch",
        )
        actual_exceptions = []
        for n in range(last + 1, tail_from):
            value = evaluate_polynomial(reciprocal, n)
            prefix_evaluations += 1
            if value == 0:
                actual_exceptions.append(n)
        _require(
            certificate.get("exceptional_n") == actual_exceptions,
            f"{key}: finite exception list mismatch",
        )
        exceptions.extend(
            {"indices": indices, "degree": degree, "n": n} for n in actual_exceptions
        )

    _require(seen == expected_keys, "one or more grid configurations are absent")
    _require(
        dataset.get("exceptional_reciprocal_count") == len(exceptions),
        "total exception count mismatch",
    )
    return {
        "status": "passed",
        "schema": dataset["schema"],
        "configurations": len(records),
        "independent_identity_points": identity_points,
        "independent_pade_taylor_coefficients": taylor_coefficients,
        "unique_nullspace_rank_checks": rank_checks,
        "positive_tail_certificates": positive_tail_certificates,
        "finite_prefix_integer_evaluations": prefix_evaluations,
        "saturated_residual_degree_bounds": saturated_residual_bounds,
        "exceptional_reciprocal_count": len(exceptions),
        "exceptions": exceptions,
        "coverage": (
            "all integers n>B, from positive shifted coefficients "
            "plus exhaustive finite prefixes"
        ),
        "method": (
            "exact Fraction Taylor-binomial convolution, "
            "independent of generator recurrence"
        ),
        "formal_verification": False,
    }


def scan_origin_defects(max_index: int = 9, max_degree: int = 3) -> dict[str, Any]:
    """Scan [0,A,B], odd 1 <= A < B <= max_index, at degrees 0..max_degree.

    A zero value is an origin defect, not evidence that the analytic
    Wronskian vanishes identically.  Every exact rational value is retained.
    """
    if max_index < 1 or max_degree < 0:
        raise ValueError("max_index must be positive and max_degree nonnegative")
    records = []
    for first, last in combinations(range(1, max_index + 1, 2), 2):
        for degree in range(max_degree + 1):
            columns = block_columns([0, first, last], degree)
            value = normalized_wronskian(columns)
            records.append(
                {
                    "indices": [0, first, last],
                    "degree": degree,
                    "columns": len(columns),
                    "normalized_wronskian_at_zero": str(value),
                    "origin_defect": value == 0,
                }
            )
    return {
        "method": "exact Fraction Taylor-binomial convolution and Gaussian elimination",
        "max_odd_index": max_index,
        "max_degree": max_degree,
        "configurations": len(records),
        "origin_defect_count": sum(record["origin_defect"] for record in records),
        "records": records,
    }


def self_check() -> dict[str, Any]:
    """Check determinant orientation, polynomial columns, and D3.3 endpoints."""
    if rational_determinant([[0, 2], [3, 4]]) != -6:
        raise AssertionError("row-swap determinant check failed")
    if rational_determinant([[1, 2], [2, 4]]) != 0:
        raise AssertionError("singular determinant check failed")
    if normalized_wronskian(block_columns([0], 4), Fraction(2, 7)) != 288:
        raise AssertionError("polynomial Wronskian check failed")
    if (
        normalized_form_wronskian([0, 0, 0], [[1], [0, 1], [0, 0, 1]], Fraction(2, 7))
        != 2
    ):
        raise AssertionError("selected-polynomial-form Wronskian check failed")
    if pade_taylor_coefficients([0, 1], [[-1, Fraction(-1, 2)], [1]], 2) != [
        0,
        0,
        Fraction(3, 8),
    ]:
        raise AssertionError("Padé remainder Taylor check failed")
    columns = block_columns([0, 3], 1)
    at_zero = normalized_wronskian(columns, 0)
    at_quarter = normalized_wronskian(columns, Fraction(1, 4))
    if at_zero != 12 or at_quarter != Fraction(-157456, 27):
        raise AssertionError("D3.3 exact endpoint check failed")
    return {
        "status": "passed",
        "columns": columns,
        "at_zero": str(at_zero),
        "at_one_quarter": str(at_quarter),
        "arithmetic": "exact rational, Python standard library only",
    }


def verify_degree_one(dataset: dict[str, Any]) -> dict[str, Any]:
    """Verify the degree-one polynomials and translated positive tails.

    Each numerator is compared with independent Taylor jets at 4*(J-1)+1
    distinct regular points.  This is enough under the proven degree bound
    4*(J-1).  The preceding reciprocal is evaluated on the polynomial only:
    for J>=8 it is a pole of f_J, so it is not a Wronskian evaluation.
    """
    _require(
        dataset.get("schema") == "brocard-d3-degree-one-v1",
        "unsupported degree-one dataset schema",
    )
    _require(
        dataset.get("identity") == "numerator = 16*Q_J^4*W(1,z,f_J,z*f_J)/f_J^2",
        "unexpected degree-one numerator normalization",
    )
    thresholds = {3: 13, 4: 7, 5: 7, 6: 8, 7: 9, 8: 9, 9: 10, 10: 11, 11: 12}
    records = dataset.get("records")
    if not isinstance(records, list) or len(records) != len(thresholds):
        raise AssertionError("expected nine degree-one records")
    seen: set[int] = set()
    identity_points = 0
    prefix_evaluations = 0
    preceding_regular_negatives = 0
    preceding_poles = 0
    exceptional_reciprocals: list[tuple[int, int]] = []
    for record in records:
        index = record.get("index")
        _require(type(index) is int and index in thresholds, "invalid degree-one index")
        _require(index not in seen, f"duplicate degree-one index {index}")
        seen.add(index)
        columns = block_columns([0, index], 1)
        numerator = _integer_coefficients(record.get("numerator"), f"J={index} raw")
        bound = 4 * (index - 1)
        _require(len(numerator) - 1 <= bound, f"J={index}: raw degree exceeds bound")
        for offset in range(bound + 1):
            point = Fraction(-offset)
            q_value = Fraction(1)
            for j in range(1, index + 1):
                q_value *= 1 - j * point
            computed = 16 * q_value**4 * normalized_wronskian(columns, point)
            _require(
                evaluate_polynomial(numerator, point) == computed,
                f"J={index}: raw polynomial identity failed at {point}",
            )
            identity_points += 1

        residual = _integer_coefficients(
            record.get("residual_primitive"), f"J={index} primitive"
        )
        _require(numerator[0] > 0, f"J={index}: raw constant is not positive")
        content = reduce(gcd, numerator, 0)
        _require(
            residual == [coefficient // content for coefficient in numerator],
            f"J={index}: primitive polynomial mismatch",
        )
        certificate = record.get("reciprocal_certificate", {})
        start = thresholds[index]
        _require(certificate.get("tail_from") == start, f"J={index}: wrong tail")
        _require(
            certificate.get("prefix_start") == index + 1
            and certificate.get("prefix_stop_exclusive") == start,
            f"J={index}: incomplete prefix coverage",
        )
        reciprocal = list(reversed(residual))
        shifted = [
            sum(
                reciprocal[k] * comb(k, r) * start ** (k - r)
                for k in range(r, len(reciprocal))
            )
            for r in range(len(reciprocal))
        ]
        _require(
            certificate.get("shifted_coefficients") == shifted,
            f"J={index}: shifted coefficients mismatch",
        )
        _require(
            all(value > 0 for value in shifted),
            f"J={index}: not all shifted coefficients are positive",
        )
        previous = evaluate_polynomial(residual, Fraction(1, start - 1))
        _require(
            record.get("at_previous_reciprocal") == str(previous),
            f"J={index}: preceding polynomial value mismatch",
        )
        if index <= 7:
            _require(
                start - 1 > index and previous < 0,
                f"J={index}: preceding regular reciprocal must be negative",
            )
            preceding_regular_negatives += 1
        else:
            _require(start - 1 == index, f"J={index}: expected preceding pole")
            preceding_poles += 1
        exceptional_n = []
        for n in range(index + 1, start):
            prefix_evaluations += 1
            if evaluate_polynomial(reciprocal, n) == 0:
                exceptional_n.append(n)
                exceptional_reciprocals.append((index, n))
        _require(
            certificate.get("exceptional_n") == exceptional_n,
            f"J={index}: finite exception list mismatch",
        )
    _require(seen == set(thresholds), "missing degree-one index")
    return {
        "status": "passed",
        "schema": dataset["schema"],
        "configurations": len(records),
        "independent_identity_points": identity_points,
        "positive_shift_certificates": len(records),
        "finite_prefix_integer_evaluations": prefix_evaluations,
        "preceding_regular_negatives": preceding_regular_negatives,
        "preceding_poles_polynomial_only": preceding_poles,
        "exceptional_reciprocals": exceptional_reciprocals,
        "thresholds": thresholds,
        "formal_verification": False,
    }


def main() -> None:
    """Run exact evaluations, reference checks, or full dataset verification."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    evaluate = commands.add_parser("evaluate", help="evaluate equal-degree blocks")
    evaluate.add_argument("--indices", type=int, nargs="+", required=True)
    evaluate.add_argument("--degree", type=int, required=True)
    evaluate.add_argument("--point", type=Fraction, default=Fraction(0))
    scan = commands.add_parser(
        "scan", help="scan odd three-block configurations at zero"
    )
    scan.add_argument("--max-index", type=int, default=9)
    scan.add_argument("--max-degree", type=int, default=3)
    commands.add_parser("self-check", help="check exact independent reference values")
    verify = commands.add_parser(
        "verify-dataset",
        help="independently verify the full version-1 certificate grid",
    )
    verify.add_argument("path", type=Path)
    degree_one = commands.add_parser(
        "verify-degree-one", help="verify degree-one raw identities and positive tails"
    )
    degree_one.add_argument("path", type=Path)
    args = parser.parse_args()
    if args.command == "evaluate":
        columns = block_columns(args.indices, args.degree)
        result = {
            "columns": columns,
            "point": str(args.point),
            "normalized_wronskian": str(normalized_wronskian(columns, args.point)),
        }
    elif args.command == "scan":
        result = scan_origin_defects(args.max_index, args.max_degree)
    elif args.command == "verify-dataset":
        result = verify_dataset(json.loads(args.path.read_text()))
    elif args.command == "verify-degree-one":
        result = verify_degree_one(json.loads(args.path.read_text()))
    else:
        result = self_check()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
