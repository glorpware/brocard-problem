"""Certify finite denominator data for the E6 elliptic construction.

The curve is E: y^2 = x^3 - 36*x and Q = (25/4, -35/8) = 2*(12, 36).
Write x(r*Q) = a_r^2/b_r^2 in lowest terms with a_r,b_r positive.

Local ranks are computed in two independent ways: affine addition over F_p,
and zeros of division polynomials. Initial valuations are obtained modulo
prime powers and checked against an exact integral divisibility sequence.
For a separate bounded range, exact rational group addition checks the reduced
x-coordinate, the positive tuple (a,b,c,d), and the denominator valuation law.
The signed y-coordinate is checked on the curve, not independently recomputed.

The division-polynomial recurrences and coordinate formula are those of
Andrew Sutherland, MIT 18.783 (Fall 2025), Lecture 5, section 5.5 and
Theorem 5.21: https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf .
The unbounded local lifting theorem is proved in the branch document;
finite checks here are not a substitute for that proof.

Run from the repository root:
  python3 scripts/geometry/elliptic_factorial_denominators.py \
    --prime-bound 1000 --factorial-bound 1000 --direct-bound 80 --output FILE
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass
from fractions import Fraction
from functools import cache
from math import factorial, gcd, isqrt, lcm
from pathlib import Path

type RationalPoint = tuple[Fraction, Fraction] | None
type FinitePoint = tuple[int, int] | None
Q: RationalPoint = (Fraction(25, 4), Fraction(-35, 8))


def primes_up_to(bound: int) -> list[int]:
    """Return all primes at most bound using an elementary exact sieve."""
    if bound < 0:
        raise ValueError("prime bound must be nonnegative")
    sieve = bytearray(b"\x01") * (bound + 1)
    for prime in range(2, isqrt(bound) + 1):
        if sieve[prime]:
            for multiple in range(prime * prime, bound + 1, prime):
                sieve[multiple] = 0
    return [prime for prime in range(2, bound + 1) if sieve[prime]]


def valuation(value: int, prime: int) -> int:
    """Return v_prime(value), rejecting the infinite valuation of zero."""
    if value == 0 or prime < 2:
        raise ValueError("valuation requires a nonzero value and prime >= 2")
    value = abs(value)
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def factorial_valuation(index: int, prime: int) -> int:
    """Compute v_prime(index!) by Legendre's formula."""
    if index < 0 or prime < 2:
        raise ValueError("factorial valuation requires index >= 0 and prime >= 2")
    result = 0
    while index:
        index //= prime
        result += index
    return result


def rational_add(left: RationalPoint, right: RationalPoint) -> RationalPoint:
    """Add two points using only Fraction arithmetic and the chord law."""
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and y == -v:
        return None
    slope = (3 * x * x - 36) / (2 * y) if left == right else (v - y) / (u - x)
    new_x = slope * slope - x - u
    return new_x, slope * (x - new_x) - y


def finite_add(left: FinitePoint, right: FinitePoint, prime: int) -> FinitePoint:
    """Add smooth points of the reduced cubic over an odd prime field."""
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % prime == 0:
        return None
    if left == right:
        slope = (3 * x * x - 36) * pow(2 * y, -1, prime) % prime
    else:
        slope = (v - y) * pow(u - x, -1, prime) % prime
    new_x = (slope * slope - x - u) % prime
    return new_x, (slope * (x - new_x) - y) % prime


def rank_by_group_law(prime: int) -> int:
    """Find the order of Q mod p by consecutive affine additions."""
    if prime == 2:
        return 1  # Q is already in the 2-adic formal group.
    if prime < 3:
        raise ValueError("local rank requires a prime >= 2")
    reduced_q = (25 * pow(4, -1, prime) % prime, -35 * pow(8, -1, prime) % prime)
    point: FinitePoint = None
    # At p=3 Q is a smooth point on the cuspidal cubic; its group has order 3.
    # At p>=5 Hasse's bound guarantees termination by this exact upper bound.
    bound = 3 if prime == 3 else prime + 1 + isqrt(4 * prime)
    for rank in range(1, bound + 1):
        point = finite_add(point, reduced_q, prime)
        if point is None:
            return rank
    raise ArithmeticError(f"no local order found for p={prime}")


def reduced_group_order(prime: int) -> int | None:
    """Count the reduced smooth group; use None for the formal point at 2."""
    if prime == 2:
        return None
    if prime == 3:
        return 3
    order = prime + 1
    for x in range(prime):
        character = pow((x * x * x - 36 * x) % prime, (prime - 1) // 2, prime)
        order += -1 if character == prime - 1 else character
    if (order - prime - 1) ** 2 > 4 * prime:
        raise ArithmeticError(f"point count violates Hasse's bound at p={prime}")
    return order


class DivisionPolynomials:
    """Evaluate division polynomials at Q modulo an odd integer.

    Store f_n = psi_n for odd n, f_n = psi_n/(2*y) for even n. The
    transformed recurrences never divide by 2*y, which is essential at
    p=5,7. Only the fixed denominators 4 and 8 are inverted.
    """

    def __init__(self, modulus: int) -> None:
        """Initialize the four small polynomials at the given odd modulus."""
        if modulus <= 1 or modulus % 2 == 0:
            raise ValueError("division-polynomial modulus must be odd and > 1")
        self.modulus = modulus
        x = 25 * pow(4, -1, modulus) % modulus
        self.twice_y = -35 * pow(4, -1, modulus) % modulus
        self.fourth_y = pow(self.twice_y, 4, modulus)
        coefficient = -36
        self.values = {
            0: 0,
            1: 1,
            2: 1,
            3: (3 * x**4 + 6 * coefficient * x * x - coefficient**2) % modulus,
            4: 2
            * (
                x**6
                + 5 * coefficient * x**4
                - 5 * coefficient**2 * x * x
                - coefficient**3
            )
            % modulus,
        }

    def _normalized(self, index: int) -> int:
        if index in self.values:
            return self.values[index]
        half = index // 2
        value = self._normalized
        if index % 2 == 0:
            result = value(half) * (
                value(half + 2) * value(half - 1) ** 2
                - value(half - 2) * value(half + 1) ** 2
            )
        else:
            left = value(half + 2) * value(half) ** 3
            right = value(half - 1) * value(half + 1) ** 3
            result = (
                self.fourth_y * left - right
                if half % 2 == 0
                else left - self.fourth_y * right
            )
        self.values[index] = result % self.modulus
        return self.values[index]

    def psi(self, index: int) -> int:
        """Return psi_index(Q) modulo modulus for index >= 0."""
        if index < 0:
            raise ValueError("division-polynomial index must be nonnegative")
        multiplier = self.twice_y if index % 2 == 0 else 1
        return self._normalized(index) * multiplier % self.modulus


def rank_by_division_polynomials(prime: int) -> int:
    """Find the first vanishing division polynomial independently of addition."""
    if prime == 2:
        return 1
    evaluator = DivisionPolynomials(prime)
    bound = 3 if prime == 3 else prime + 1 + isqrt(4 * prime)
    for rank in range(1, bound + 1):
        if evaluator.psi(rank) == 0:
            return rank
    raise ArithmeticError(f"no division-polynomial rank found for p={prime}")


def initial_valuation(prime: int, rank: int) -> int:
    """Find v_p(psi_rank(Q)) with adaptive exact modular precision."""
    if prime == 2:
        return 1
    exponent = 1
    while True:
        residue = DivisionPolynomials(prime**exponent).psi(rank)
        if residue:
            return valuation(residue, prime)
        exponent += 1


@cache
def integral_eds(index: int) -> int:
    """Return W_n = 2^(n^2-1) psi_n(Q) by the integer EDS recurrence.

    Unlike modular evaluation this uses the original Ward recurrence,
    including exact division by W_2. It is an independent implementation
    for checking small coordinates and all recorded initial valuations.
    """
    if index < 0:
        return -integral_eds(-index)
    initial = (0, 1, -70, -1_319_901, 241_717_895_860)
    if index <= 4:
        return initial[index]
    half = index // 2
    if index % 2:
        return (
            integral_eds(half + 2) * integral_eds(half) ** 3
            - integral_eds(half - 1) * integral_eds(half + 1) ** 3
        )
    numerator = integral_eds(half) * (
        integral_eds(half + 2) * integral_eds(half - 1) ** 2
        - integral_eds(half - 2) * integral_eds(half + 1) ** 2
    )
    quotient, remainder = divmod(numerator, -70)
    if remainder:
        raise ArithmeticError(f"EDS division is not exact at n={index}")
    return quotient


def eds_coordinates(index: int) -> tuple[int, int]:
    """Recover the reduced positive square roots (a_r,b_r) from W_r."""
    if index < 1:
        raise ValueError("coordinate index must be positive")
    value = integral_eds(index)
    numerator = 25 * value * value - integral_eds(index - 1) * integral_eds(index + 1)
    denominator = 4 * value * value
    common = gcd(numerator, denominator)
    numerator //= common
    denominator //= common
    a, b = isqrt(numerator), isqrt(denominator)
    if a * a != numerator or b * b != denominator:
        raise ArithmeticError(f"x({index}Q) is not a rational square")
    return a, b


@dataclass(frozen=True)
class LocalData:
    """The local rank and the initial denominator valuation at a prime."""

    prime: int
    rank: int
    initial_valuation: int
    reduced_group_order: int | None = None

    def threshold(self, exponent: int) -> int:
        """Return the local index divisor required by p^exponent | b_r."""
        if exponent < 0:
            raise ValueError("required valuation must be nonnegative")
        if exponent == 0:
            return 1
        power: int = self.prime ** max(0, exponent - self.initial_valuation)
        return self.rank * power

    def denominator_valuation(self, index: int) -> int:
        """Predict the exact local valuation by the proved lifting law."""
        if index < 1:
            raise ValueError("index must be positive")
        if index % self.rank:
            return 0
        return self.initial_valuation + valuation(index // self.rank, self.prime)


def local_data(prime: int) -> LocalData:
    """Cross-check the two local ranks and two initial valuations."""
    rank = rank_by_group_law(prime)
    polynomial_rank = rank_by_division_polynomials(prime)
    if rank != polynomial_rank:
        raise ArithmeticError(f"local rank disagreement at p={prime}")
    initial = initial_valuation(prime, rank)
    _, denominator = eds_coordinates(rank)
    if initial != valuation(denominator, prime):
        raise ArithmeticError(f"initial valuation disagreement at p={prime}")
    order = reduced_group_order(prime)
    if prime >= 5 and (order is None or order % (4 * rank) or rank >= prime):
        raise ArithmeticError(f"rank violates the doubled-point bound at p={prime}")
    return LocalData(prime, rank, initial, order)


def factorial_index(index: int, records: list[LocalData]) -> int:
    """Compute R_index from a complete prime table through index."""
    expected_primes = primes_up_to(index)
    relevant_records = [record for record in records if record.prime <= index]
    actual_primes = [record.prime for record in relevant_records]
    if actual_primes != expected_primes:
        raise ValueError(
            "local records must contain every prime through index in order"
        )
    result = 1
    for record in relevant_records:
        result = lcm(result, record.threshold(factorial_valuation(index, record.prime)))
    return result


def direct_checks(bound: int, records: list[LocalData]) -> dict[str, object]:
    """Check reduced x, the positive square tuple, and lifting on 1..bound."""
    if bound < 0:
        raise ValueError("direct bound must be nonnegative")
    point: RationalPoint = None
    digest = hashlib.sha256()
    examples: list[dict[str, int]] = []
    first_factorial_indices: dict[int, int] = {}
    checks = 0
    for index in range(1, bound + 1):
        point = rational_add(point, Q)
        if point is None:
            raise ArithmeticError("nonzero multiple unexpectedly equals infinity")
        x, y = point
        if y * y != x**3 - 36 * x:
            raise ArithmeticError(f"curve equation failed at r={index}")
        a, b = eds_coordinates(index)
        if x != Fraction(a * a, b * b):
            raise ArithmeticError(f"rational/EDS coordinate disagreement at r={index}")
        if gcd(a, b) != 1 or b != 2 * abs(integral_eds(index)):
            raise ArithmeticError(f"unexpected denominator cancellation at r={index}")
        minus, plus = a * a - 6 * b * b, a * a + 6 * b * b
        c, d = isqrt(minus), isqrt(plus)
        if c * c != minus or d * d != plus:
            raise ArithmeticError(f"coupled square equation failed at r={index}")
        for record in records:
            actual = valuation(b, record.prime)
            predicted = record.denominator_valuation(index)
            if actual != predicted:
                raise ArithmeticError(
                    f"lifting disagreement at r={index}, p={record.prime}"
                )
            checks += 1
        for value in (index, a, b, c, d):
            raw = value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
            digest.update(len(raw).to_bytes(8, "big"))
            digest.update(raw)
        if index <= 6:
            examples.append({"r": index, "a": a, "b": b, "c": c, "d": d})
        for n in range(8):
            if n not in first_factorial_indices and b % factorial(n) == 0:
                first_factorial_indices[n] = index
    return {
        "range": [1, bound] if bound else [],
        "coordinate_methods": ["Fraction affine addition", "integer EDS recurrence"],
        "valuation_comparisons": checks,
        "coordinate_sha256": digest.hexdigest(),
        "examples": examples,
        "first_factorial_indices_by_direct_search": first_factorial_indices,
    }


def build_report(
    prime_bound: int, factorial_bound: int, direct_bound: int
) -> dict[str, object]:
    """Compute an exact, deterministic finite report with all checks enabled."""
    if factorial_bound < 0 or factorial_bound > prime_bound:
        raise ValueError("factorial bound must lie between zero and prime bound")
    records = [local_data(prime) for prime in primes_up_to(prime_bound)]
    indices = [factorial_index(index, records) for index in range(factorial_bound + 1)]
    sequence_digest = hashlib.sha256()
    primes = {record.prime for record in records}
    radical = 1
    quotient_ranges: list[dict[str, int]] = []
    for index, value in enumerate(indices):
        if factorial(index) % value or (index and value % indices[index - 1]):
            raise ArithmeticError(
                f"factorial index divisibility check failed at n={index}"
            )
        if index in primes:
            radical *= index
        if index >= 3:
            upper = 3 * factorial(index) // radical
            if upper % value:
                raise ArithmeticError(f"primorial index bound failed at n={index}")
            quotient = upper // value
            if quotient_ranges and quotient_ranges[-1]["quotient"] == quotient:
                quotient_ranges[-1]["n_max"] = index
            else:
                quotient_ranges.append(
                    {"n_min": index, "n_max": index, "quotient": quotient}
                )
        sequence_digest.update(f"{index}:{value}\n".encode("ascii"))
    selected = set(range(min(30, factorial_bound) + 1))
    selected.update(
        n
        for n in (50, 100, 200, 211, 421, 422, 423, 500, 1000, factorial_bound)
        if n <= factorial_bound
    )
    direct = direct_checks(direct_bound, records)
    first_indices = direct["first_factorial_indices_by_direct_search"]
    if not isinstance(first_indices, dict):
        raise TypeError("direct search did not return the expected mapping")
    for n, value in first_indices.items():
        if n <= factorial_bound and value != indices[n]:
            raise ArithmeticError(f"direct search disagrees with R_n at n={n}")
    return {
        "schema": 1,
        "curve": "y^2=x^3-36*x",
        "point": {"x": "25/4", "y": "-35/8"},
        "bounds": {
            "prime_bound": prime_bound,
            "factorial_bound": factorial_bound,
            "direct_bound": direct_bound,
        },
        "local_methods": [
            "affine group law over F_p",
            "division polynomial zeros mod p",
        ],
        "valuation_methods": [
            "adaptive prime-power division polynomials",
            "exact integer EDS",
        ],
        "local_data": [asdict(record) for record in records],
        "exceptional_initial_valuations": [
            asdict(record) for record in records if record.initial_valuation > 1
        ],
        "factorial_indices": [
            {"n": index, "R_n": str(indices[index])} for index in sorted(selected)
        ],
        "factorial_checks": {
            "range": [0, factorial_bound],
            "all_R_n_divide_factorial": True,
            "all_R_n_divide_R_next": True,
            "all_R_n_divide_3_factorial_over_radical_for_n_ge_3": True,
            "quotient_3_factorial_over_radical_R_n": quotient_ranges,
            "complete_sequence_sha256": sequence_digest.hexdigest(),
            "hash_encoding": "ASCII lines n:R_n followed by newline, all n in range",
            "last_index_decimal_digits": len(str(indices[-1])),
        },
        "direct_checks": direct,
        "scope": (
            "Finite arithmetic checks; the branch document supplies "
            "the unbounded lifting proof."
        ),
    }


def main() -> None:
    """Write the reproducible report requested on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-bound", type=int, default=1000)
    parser.add_argument("--factorial-bound", type=int, default=1000)
    parser.add_argument("--direct-bound", type=int, default=80)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    report = build_report(
        arguments.prime_bound, arguments.factorial_bound, arguments.direct_bound
    )
    serialized = json.dumps(report, indent=2) + "\n"
    if arguments.output is None:
        print(serialized, end="")
    else:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(serialized, encoding="utf-8")
        print(f"Wrote {arguments.output}")


if __name__ == "__main__":
    main()
