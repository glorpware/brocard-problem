"""Extend the exact E6 local table without constructing enormous rational points.

For E: y^2=x^3-36*x and Q=(25/4,-35/8), compute the local rank r_p and
initial denominator valuation lambda_p. Method A uses the CM point count
and Jacobian scalar multiplication. Method B uses affine baby steps and
giant steps. Division polynomials separately certify the exact order.
Two modular recurrences independently check each initial valuation at
p != 2,5,7; the three omitted primes have explicit small exact witnesses.

Primary sources:
* P. G. Walsh (2022), Theorem 2.1, DOI 10.33039/ami.2022.11.003:
  https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_55_from184to188.pdf
* A. Sutherland, MIT 18.783 (2021), Lecture 7, Algorithms 7.4 and 7.9:
  https://math.mit.edu/classes/18.783/2021/LectureNotes7.pdf
* A. Sutherland, MIT 18.783 (2025), Lecture 5, sections 5.3--5.5,
  Theorem 5.21: https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf

All decisions use exact integers. This is finite evidence, not an assertion
that 211 is the only exceptional prime without a bound.

Run from the repository root:
  python3 scripts/geometry/elliptic_factorial_local_extension.py \
    --bound 100000 --output docs/computations/elliptic-factorial-local-extension.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from functools import cache
from math import factorial, isqrt, lcm
from pathlib import Path

type AffinePoint = tuple[int, int] | None
type JacobianPoint = tuple[int, int, int]
INFINITY: JacobianPoint = (1, 1, 0)
Q_JACOBIAN: JacobianPoint = (25, -35, 2)


def primes_up_to(bound: int) -> list[int]:
    """List all primes through a nonnegative bound by an exact sieve."""
    if bound < 0:
        raise ValueError("bound must be nonnegative")
    sieve = bytearray(b"\x01") * (bound + 1)
    for prime in range(2, isqrt(bound) + 1):
        if sieve[prime]:
            for multiple in range(prime * prime, bound + 1, prime):
                sieve[multiple] = 0
    return [prime for prime in range(2, bound + 1) if sieve[prime]]


def factorization(value: int) -> dict[int, int]:
    """Factor a positive integer by exact trial division."""
    if value < 1:
        raise ValueError("factorization requires a positive integer")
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


def valuation(value: int, prime: int) -> int:
    """Compute a finite prime valuation; callers supply an actual prime."""
    if value == 0 or prime < 2:
        raise ValueError("valuation requires nonzero value and prime >= 2")
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def factorial_valuation(index: int, prime: int) -> int:
    """Evaluate Legendre's formula without forming the factorial."""
    if index < 0 or prime < 2:
        raise ValueError("factorial valuation requires index >= 0 and prime >= 2")
    result = 0
    while index:
        index //= prime
        result += index
    return result


def affine_add(left: AffinePoint, right: AffinePoint, prime: int) -> AffinePoint:
    """Add points over F_p by the affine chord-and-tangent formulas."""
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % prime == 0:
        return None
    numerator, denominator = (
        (3 * x * x - 36, 2 * y) if left == right else (v - y, u - x)
    )
    slope = numerator * pow(denominator, -1, prime) % prime
    new_x = (slope * slope - x - u) % prime
    return new_x, (slope * (x - new_x) - y) % prime


def jacobian_double(point: JacobianPoint, prime: int) -> JacobianPoint:
    """Double a Jacobian point over F_p, handling infinity and 2-torsion."""
    x, y, z = point
    if y % prime == 0 or z % prime == 0:
        return INFINITY
    yy = y * y % prime
    slope_numerator = (3 * x * x - 36 * pow(z, 4, prime)) % prime
    four_xyy = 4 * x * yy % prime
    new_x = (slope_numerator**2 - 2 * four_xyy) % prime
    new_y = (slope_numerator * (four_xyy - new_x) - 8 * yy * yy) % prime
    return new_x, new_y, 2 * y * z % prime


def jacobian_add(
    left: JacobianPoint, right: JacobianPoint, prime: int
) -> JacobianPoint:
    """Add Jacobian points using a formula independent of affine division."""
    x1, y1, z1 = left
    x2, y2, z2 = right
    if z1 % prime == 0:
        return right
    if z2 % prime == 0:
        return left
    u1, u2 = x1 * z2 * z2 % prime, x2 * z1 * z1 % prime
    s1, s2 = y1 * pow(z2, 3, prime) % prime, y2 * pow(z1, 3, prime) % prime
    horizontal, vertical = (u2 - u1) % prime, (s2 - s1) % prime
    if horizontal == 0:
        return jacobian_double(left, prime) if vertical == 0 else INFINITY
    square = horizontal * horizontal % prime
    cube = square * horizontal % prime
    new_x = (vertical * vertical - cube - 2 * u1 * square) % prime
    new_y = (vertical * (u1 * square - new_x) - s1 * cube) % prime
    return new_x, new_y, horizontal * z1 * z2 % prime


def jacobian_multiply(index: int, prime: int) -> JacobianPoint:
    """Compute index*Q by binary Jacobian scalar multiplication."""
    if index < 0:
        raise ValueError("scalar must be nonnegative")
    result, point = INFINITY, Q_JACOBIAN
    while index:
        if index % 2:
            result = jacobian_add(result, point, prime)
        index //= 2
        if index:
            point = jacobian_double(point, prime)
    return result


def cm_group_order(prime: int) -> int:
    """Count E(F_p) by Walsh's CM formula for a good prime p>=5.

    For p=1 mod 4 choose p=a^2+b^2 with a=1 mod 4 and b positive even.
    Since -36 is a square modulo p, its quartic character is +/-1 and
    the trace is 2*a times that character. For p=3 mod 4 the trace is 0.
    """
    if prime < 5:
        raise ValueError("CM count requires a good prime >= 5")
    if prime % 4 == 3:
        return prime + 1
    for odd in range(1, isqrt(prime) + 1, 2):
        even = isqrt(prime - odd * odd)
        if even * even + odd * odd != prime:
            continue
        signed_odd = odd if odd % 4 == 1 else -odd
        quartic_character = pow(-36, (prime - 1) // 4, prime)
        if quartic_character not in (1, prime - 1):
            raise ArithmeticError("unexpected quartic character for -36")
        trace = 2 * signed_odd * (1 if quartic_character == 1 else -1)
        return prime + 1 - trace
    raise ArithmeticError(f"no sum-of-two-squares representation at p={prime}")


def rank_by_cm_jacobian(prime: int) -> tuple[int, int]:
    """Find Q's order by factoring the CM count and removing redundant factors."""
    order = cm_group_order(prime)
    if order % 4:
        raise ArithmeticError("CM group order violates full rational 2-torsion")
    rank = order // 4
    if jacobian_multiply(rank, prime)[2] % prime:
        raise ArithmeticError("the CM count does not annihilate the doubled point")
    for divisor in factorization(rank):
        while rank % divisor == 0:
            if jacobian_multiply(rank // divisor, prime)[2] % prime:
                break
            rank //= divisor
    return rank, order


def rank_by_affine_bsgs(prime: int) -> int:
    """Find the exact order using independent affine baby/giant steps.

    Search [1, floor((p+1+floor(2*sqrt(p)))/4)]. Ascending giant blocks
    make the first collision the least positive annihilating index.
    """
    if prime < 5:
        raise ValueError("baby/giant rank requires a good prime >= 5")
    point_q = (
        25 * pow(4, -1, prime) % prime,
        -35 * pow(8, -1, prime) % prime,
    )
    bound = (prime + 1 + isqrt(4 * prime)) // 4
    width = isqrt(bound) + 1
    babies: dict[AffinePoint, int] = {None: 0}
    point: AffinePoint = None
    for index in range(1, width):
        point = affine_add(point, point_q, prime)
        if point is None:
            return index
        if point in babies:
            raise ArithmeticError("unexpected collision before the first identity")
        babies[point] = index
    step = affine_add(point, point_q, prime)
    if step is None:
        return width
    point = step
    for giant in range(1, (bound + width - 1) // width + 1):
        if point in babies:
            rank = giant * width - babies[point]
            if not 0 < rank <= bound:
                raise ArithmeticError("baby/giant rank lies outside its proved bound")
            return rank
        point = affine_add(point, step, prime)
    raise ArithmeticError(f"no baby/giant rank found at p={prime}")


class NormalizedDivisionPolynomials:
    """Evaluate psi_n(Q) mod an odd integer without dividing by 2*y(Q)."""

    def __init__(self, modulus: int) -> None:
        """Set the small values and the factor (2*y)^4."""
        if modulus <= 1 or modulus % 2 == 0:
            raise ValueError("modulus must be odd and > 1")
        self.modulus = modulus
        x = 25 * pow(4, -1, modulus) % modulus
        self.twice_y = -35 * pow(4, -1, modulus) % modulus
        self.fourth_y = pow(self.twice_y, 4, modulus)
        self.values = {
            0: 0,
            1: 1,
            2: 1,
            3: (3 * x**4 - 216 * x * x - 1296) % modulus,
            4: 2 * (x**6 - 180 * x**4 - 6480 * x * x + 46656) % modulus,
        }

    def normalized(self, index: int) -> int:
        """Evaluate f_n=psi_n for odd n and psi_n/(2y) for even n."""
        if index < 0:
            raise ValueError("division-polynomial index must be nonnegative")
        if index in self.values:
            return self.values[index]
        half = index // 2
        value = self.normalized
        if index % 2 == 0:
            result = value(half) * (
                value(half + 2) * value(half - 1) ** 2
                - value(half - 2) * value(half + 1) ** 2
            )
        else:
            first = value(half + 2) * value(half) ** 3
            second = value(half - 1) * value(half + 1) ** 3
            result = (
                first * self.fourth_y - second
                if half % 2 == 0
                else first - second * self.fourth_y
            )
        self.values[index] = result % self.modulus
        return self.values[index]

    def psi(self, index: int) -> int:
        """Return the division polynomial at Q modulo the chosen modulus."""
        multiplier = self.twice_y if index % 2 == 0 else 1
        return self.normalized(index) * multiplier % self.modulus


def ward_modular(index: int, modulus: int) -> int:
    """Evaluate W_n by the original Ward recurrence, reducing at every step.

    W_n=2^(n^2-1)*psi_n(Q); the modular inverse of W_2=-70 exists
    for the prime powers used here except at 2,5,7. Those primes use
    separate exact initial witnesses instead of this function.
    """
    if index < 0 or modulus <= 1:
        raise ValueError("Ward evaluation requires index >= 0 and modulus > 1")
    inverse = pow(-70, -1, modulus)

    @cache
    def value(n: int) -> int:
        if n <= 4:
            return (0, 1, -70, -1319901, 241717895860)[n] % modulus
        half = n // 2
        if n % 2:
            return (
                value(half + 2) * pow(value(half), 3, modulus)
                - value(half - 1) * pow(value(half + 1), 3, modulus)
            ) % modulus
        return (
            value(half)
            * (
                value(half + 2) * pow(value(half - 1), 2, modulus)
                - value(half - 2) * pow(value(half + 1), 2, modulus)
            )
            * inverse
        ) % modulus

    return value(index)


def initial_depth(prime: int, rank: int) -> int:
    """Cross-check the initial valuation by two adaptive modular recurrences."""
    if prime < 2 or rank < 1:
        raise ValueError("initial depth requires prime >= 2 and positive rank")
    if prime == 2:
        if rank != 1:
            raise ValueError("the known 2-adic rank is 1")
        return valuation(2, 2)
    if prime in (5, 7):
        if rank != 2:
            raise ValueError("the known rank at 5 and 7 is 2")
        # Q's double has x-coordinate 1201^2/140^2 in lowest terms.
        return valuation(140, prime)
    precision = 2
    while True:
        modulus = prime**precision
        psi = NormalizedDivisionPolynomials(modulus).psi(rank)
        ward = ward_modular(rank, modulus)
        if psi * pow(2, rank * rank - 1, modulus) % modulus != ward:
            raise ArithmeticError(f"modular recurrence disagreement at p={prime}")
        if psi:
            result = valuation(psi, prime)
            if result < 1 or valuation(ward, prime) != result:
                raise ArithmeticError(f"invalid initial depth at p={prime}")
            return result
        precision += 1


@dataclass(frozen=True)
class LocalRecord:
    """A checked local record; group_order=None at the formal prime 2."""

    prime: int
    rank: int
    initial_valuation: int
    group_order: int | None

    def row(self) -> list[int | None]:
        """Return the compact certificate row in the declared column order."""
        return [self.prime, self.rank, self.initial_valuation, self.group_order]


def local_record(prime: int) -> LocalRecord:
    """Compute and independently certify all local data at one prime."""
    if prime == 2:
        return LocalRecord(2, 1, initial_depth(2, 1), None)
    if prime == 3:
        return LocalRecord(3, 3, initial_depth(3, 3), 3)
    rank, order = rank_by_cm_jacobian(prime)
    if rank != rank_by_affine_bsgs(prime):
        raise ArithmeticError(f"rank algorithms disagree at p={prime}")
    evaluator = NormalizedDivisionPolynomials(prime)
    if evaluator.psi(rank):
        raise ArithmeticError(f"division polynomial does not annihilate at p={prime}")
    for divisor in factorization(rank):
        if evaluator.psi(rank // divisor) == 0:
            raise ArithmeticError(
                f"division-polynomial rank is not minimal at p={prime}"
            )
    return LocalRecord(prime, rank, initial_depth(prime, rank), order)


def quotient_ranges(records: list[LocalRecord], bound: int) -> list[dict[str, int]]:
    """Assemble D_n=3*n!/(rad(n!)*R_n) by exact prime exponents.

    Rank contributions h_q(n)=max_{p<=n}v_q(r_p) are accumulated directly.
    At each change, verify that they fit in 3*n!/rad(n!). The only possible
    deficits then occur at primes whose initial valuation exceeds one.
    """
    if [record.prime for record in records] != primes_up_to(bound):
        raise ValueError("records must cover exactly all primes through bound in order")
    by_prime = {record.prime: record for record in records}
    exceptions = [record for record in records if record.initial_valuation > 1]
    rank_depth: dict[int, int] = {}
    ranges: list[dict[str, int]] = []
    for index in range(2, bound + 1):
        if index in by_prime:
            for prime, exponent in factorization(by_prime[index].rank).items():
                rank_depth[prime] = max(rank_depth.get(prime, 0), exponent)
                budget = factorial_valuation(index, prime) - 1 + (prime == 3)
                if rank_depth[prime] > budget:
                    raise ArithmeticError("rank depth exceeds the factorial budget")
        if index < 3:
            continue
        quotient = 1
        for record in exceptions:
            prime = record.prime
            if prime > index:
                break
            exponent = factorial_valuation(index, prime)
            deficit = (
                exponent
                - 1
                - max(0, exponent - record.initial_valuation, rank_depth.get(prime, 0))
            )
            if deficit < 0:
                raise ArithmeticError("negative exponent in the factorial quotient")
            quotient *= prime**deficit
        if ranges and ranges[-1]["quotient"] == quotient:
            ranges[-1]["n_max"] = index
        else:
            ranges.append({"n_min": index, "n_max": index, "quotient": quotient})
    return ranges


def exact_period(index: int, records: list[LocalRecord]) -> int:
    """Assemble a selected exact R_n directly, for bounded comparison cases."""
    relevant = [record for record in records if record.prime <= index]
    if [record.prime for record in relevant] != primes_up_to(index):
        raise ValueError("local records do not cover the required primes in order")
    period = 1
    for record in relevant:
        exponent = max(
            0, factorial_valuation(index, record.prime) - record.initial_valuation
        )
        power: int = record.prime**exponent
        period = lcm(period, record.rank * power)
    return period


def compare_reference(
    records: list[LocalRecord], reference: Path, bound: int
) -> dict[str, object]:
    """Compare with the previous certificate's independently checked small data."""
    raw = reference.read_bytes()
    old = json.loads(raw)
    by_prime = {record.prime: record for record in records}
    local_comparisons = 0
    for item in old["local_data"]:
        prime = int(item["prime"])
        if prime not in by_prime:
            continue
        expected = [
            prime,
            item["rank"],
            item["initial_valuation"],
            item["reduced_group_order"],
        ]
        if by_prime[prime].row() != expected:
            raise ArithmeticError(f"previous certificate disagrees at p={prime}")
        local_comparisons += 1
    period_comparisons = 0
    for item in old["factorial_indices"]:
        index = int(item["n"])
        if index > bound:
            continue
        if exact_period(index, records) != int(item["R_n"]):
            raise ArithmeticError(f"previous period certificate disagrees at n={index}")
        period_comparisons += 1
    return {
        "file": reference.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "local_records_compared": local_comparisons,
        "selected_periods_compared": period_comparisons,
    }


def build_report(bound: int, reference: Path) -> dict[str, object]:
    """Compute a deterministic finite certificate with all crosschecks enabled."""
    records = [local_record(prime) for prime in primes_up_to(bound)]
    exceptions = [record for record in records if record.initial_valuation > 1]
    ranges = quotient_ranges(records, bound)
    rank_crossings = []
    for exception in exceptions:
        hits = [record for record in records if record.rank % exception.prime == 0]
        rank_crossings.append(
            {
                "exceptional_prime": exception.prime,
                "count": len(hits),
                "first": hits[0].row() if hits else None,
                "witnesses": [record.row() for record in hits],
            }
        )
    # At selected small indices check the exponent formula against direct lcm.
    for index in range(3, min(bound, 1000) + 1):
        period = exact_period(index, records)
        radical = 1
        for prime in primes_up_to(index):
            radical *= prime
        exact = 3 * factorial(index) // radical
        if exact % period:
            raise ArithmeticError("selected exact period does not divide the bound")
        matching = next(row for row in ranges if row["n_min"] <= index <= row["n_max"])
        if exact // period != matching["quotient"]:
            raise ArithmeticError("exponent and direct-lcm quotients disagree")
    rows = [record.row() for record in records]
    canonical = json.dumps(rows, separators=(",", ":")).encode("ascii")
    return {
        "schema": 1,
        "bound": bound,
        "curve": "y^2=x^3-36*x",
        "point": {"x": "25/4", "y": "-35/8"},
        "columns": ["prime", "rank", "initial_valuation", "group_order"],
        "local_data": rows,
        "local_data_sha256": hashlib.sha256(canonical).hexdigest(),
        "hash_encoding": "ASCII compact JSON of local_data with separators comma/colon",
        "methods": {
            "rank_a": (
                "Walsh CM order, factor reduction with Jacobian scalar multiplication"
            ),
            "rank_b": "Affine baby-step/giant-step search of the exact Hasse/4 bound",
            "rank_certificate": (
                "psi_r=0 and psi_(r/q)!=0 for every prime divisor q of r"
            ),
            "valuation_a": (
                "Normalized division polynomials modulo adaptive prime powers"
            ),
            "valuation_b": "Original Ward recurrence modulo adaptive prime powers",
            "exact_small_primes": "p=2: b_1=2; p=5,7: b_2=140; p=3: smooth cusp rank 3",
            "quotient": (
                "Cumulative rank prime exponents plus local valuation thresholds"
            ),
        },
        "counts": {
            "all_primes": len(records),
            "good_primes_two_rank_methods": sum(
                record.prime >= 5 for record in records
            ),
            "primes_two_modular_valuation_methods": sum(
                record.prime not in (2, 5, 7) for record in records
            ),
            "quotient_indices_checked": max(0, bound - 2),
            "direct_lcm_quotient_comparisons": max(0, min(bound, 1000) - 2),
        },
        "exceptions": [record.row() for record in exceptions],
        "cross_ranks": rank_crossings,
        "quotient_3_factorial_over_radical_R_n": ranges,
        "reference_comparison": compare_reference(records, reference, bound),
        "scope": (
            "All conclusions about the absence of further exceptional primes "
            "stop at bound."
        ),
    }


def main() -> None:
    """Write the finite certificate requested by the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=100000)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--reference",
        type=Path,
        default=Path(__file__).resolve().parents[2]
        / "docs/computations/elliptic-factorial-denominators.json",
    )
    arguments = parser.parse_args()
    report = build_report(arguments.bound, arguments.reference)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(report, separators=(",", ":")) + "\n", encoding="utf-8"
    )
    print(f"Wrote {arguments.output}")
    print(json.dumps({"counts": report["counts"], "exceptions": report["exceptions"]}))


if __name__ == "__main__":
    main()
