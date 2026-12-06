"""Exact half-phase counts of claim K2.6, without the mpmath library.

    python half_phase_counts.py

For p = 1, k = 2 it counts the bases 2 <= m <= M whose real factorial index X, with
Gamma(X+1) = m^2 - 1, has fractional part below 1/2. A base counts when
j! <= m^2 - 1 <= Gamma(j+3/2) for some j. Gamma(j+3/2) is a rational multiple of
sqrt(pi), and pi is enclosed by Machin's formula in integer fixed point. Compares the
integer columns with half_phase.csv; the decimal columns are not recomputed.
"""

# --- Imports --- #
import csv
import math
from pathlib import Path

# --- Configuration --- #
ENDPOINTS = (4, 5, 7, 10, 25, 50, 100, 200)
GUARD_DIGITS = 40


################################################################
def arctan_inverse(x: int, scale: int) -> tuple[int, int]:
    """Return bounds for scale * arctan(1/x) from its alternating series."""
    total, term, k, power = 0, 0, 0, x
    while True:
        term = scale // ((2 * k + 1) * power)
        if term == 0:
            break
        total += -term if k % 2 else term
        power *= x * x
        k += 1
    # Each floor division loses less than 1, and the tail is below 1.
    return total - k - 1, total + k + 1


################################################################
def half_floor(j: int, scale: int, low_pi: int, high_pi: int) -> int:
    """Return floor(Gamma(j + 3/2)) = floor(sqrt(pi) * (2j+2)! / (4^(j+1) (j+1)!))."""
    top = math.factorial(2 * j + 2)
    bottom = 4 ** (j + 1) * math.factorial(j + 1)
    low = math.isqrt(top * top * low_pi // (bottom * bottom * scale))
    high = math.isqrt(top * top * high_pi // (bottom * bottom * scale))
    assert low == high, "more precision needed"
    return low


################################################################
def counts(endpoints: tuple[int, ...]) -> list[tuple[int, str, int, int, int]]:
    """Return (J, phase, M, count, admissible bases) for both cutoffs of each J."""
    last = max(endpoints)
    digits = 2 * len(str(math.factorial(last + 1))) + GUARD_DIGITS
    scale = 10**digits
    five, other = arctan_inverse(5, scale), arctan_inverse(239, scale)
    low_pi = 16 * five[0] - 4 * other[1]
    high_pi = 16 * five[1] - 4 * other[0]
    cells = {}
    for j in range(2, last + 1):
        # m^2 - 1 >= j! and m^2 - 1 < Gamma(j + 3/2), which is irrational.
        cells[j] = (
            math.isqrt(math.factorial(j)) + 1,
            math.isqrt(half_floor(j, scale, low_pi, high_pi) + 1),
        )
    rows = []
    for j in endpoints:
        for phase, largest in (
            ("0", math.isqrt(math.factorial(j) + 1)),
            ("1/2", cells[j][1]),
        ):
            total = sum(
                max(0, min(upper, largest) - first + 1)
                for first, upper in cells.values()
            )
            rows.append((j, phase, largest, total, largest - 1))
    return rows


################################################################
def main() -> None:
    """Compare with the edition's integer columns."""
    with Path("half_phase.csv").open(newline="") as file:
        expected = [
            (
                int(r["integer_index_J"]),
                r["endpoint_phase"],
                int(r["maximum_base_M"]),
                int(r["half_phase_count_exact"]),
                int(r["admissible_bases_exact"]),
            )
            for r in csv.DictReader(file)
        ]
    assert counts(ENDPOINTS) == expected
    last_zero, last_half = expected[-2], expected[-1]
    print(f"{len(expected)} rows agree;", end=" ")
    print(f"J=200: {last_zero[3] / last_zero[4]:.6f} {last_half[3] / last_half[4]:.6f}")


if __name__ == "__main__":
    main()
