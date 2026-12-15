"""Check the finite signed spline data used in C10.59 by two integer methods.

Run python3 -I scripts/analytic/signed_spline.py from the repository root.
The table and capital letters below use the normalization of C10.59.
"""

# --- Imports --- #
import json
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

# --- Configuration --- #
DATA = Path(__file__).resolve().parents[2] / "docs/data/c-signed-spline.json"
HALF_LENGTH = 230
BLOCK = 50
TARGET = Fraction(81073054, 10**8)
NEGATIVE_LAG = 240
EXPECTED = (235383653159524, 3614010834768, 425470180814341368)


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Certificate:
    """Autocorrelation from lag zero, integral, thrice b and thirty times the cap."""

    lags: tuple[int, ...]
    total: int
    norm: int
    cap: int


# --- Profile --- #


################################################################
def read_heights(path: Path) -> list[int]:
    """Validate the left half, including the center, and reflect it once."""
    values: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(values, list) or len(values) != HALF_LENGTH:
        raise ValueError(f"expected {HALF_LENGTH} heights")
    heights = []
    for index, value in enumerate(values):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"expected an integer height at {index}")
        heights.append(value)
    return heights + heights[-2::-1]


# --- Direct sums --- #


################################################################
def shifted(values: Sequence[int]) -> Certificate:
    """Use nonnegative shifts with their individual moment weights."""
    lags = []
    for k in range(len(values)):
        lag = sum(x * values[j + k] for j, x in enumerate(values[: len(values) - k]))
        lags.append(lag)
    norm = 2 * lags[0] + lags[1]
    cap = 14 * lags[0] + 61 * abs(lags[1])
    cap += 60 * sum(k * abs(a) for k, a in enumerate(lags[2:], 2))
    return Certificate(tuple(lags), sum(values) ** 2, norm, cap)


# --- Integer square --- #


################################################################
def squared(values: Sequence[int]) -> Certificate:
    """Square a centered symmetric polynomial and use both signs of each lag."""
    n = len(values)
    if list(values) != list(reversed(values)):
        raise ValueError("polynomial must be symmetric")
    bound = n * max(map(abs, values)) ** 2
    base = 2 * max(bound, 1) + 1
    number = 0
    for v in values:
        number = number * base + v
    number *= number
    lags = []
    total = 0
    moment = Fraction()
    weight = (Fraction(7, 15), Fraction(61, 60))
    for k in range(1 - n, n):
        number, digit = divmod(number + bound, base)
        a = digit - bound
        total += a
        if k >= 0:
            lags.append(a)
        distance = abs(k)
        moment += abs(a) * (weight[distance] if distance < 2 else distance)
    if number:
        raise ArithmeticError("unexpected leading coefficient")
    # Integrate f squared on each unit interval, including both outer ramps.
    norm = sum(x * x + x * y + y * y for x, y in pairwise([0, *values, 0]))
    cap = 30 * moment
    if cap.denominator != 1:
        raise ArithmeticError("expected an integral scaled cap")
    return Certificate(tuple(lags), total, norm, cap.numerator)


# --- Verification --- #


################################################################
def verify(first: Certificate, second: Certificate) -> Fraction:
    """Check both methods against each other and the reported moments and sign."""
    if first != second:
        raise ArithmeticError("spline methods disagree")
    if len(first.lags) != 2 * HALF_LENGTH - 1:
        raise ValueError("incorrect lag range")
    if (first.total, first.norm, first.cap) != EXPECTED:
        raise ArithmeticError("incorrect moments")
    k = NEGATIVE_LAG
    value = first.lags[k - 1] + 4 * first.lags[k] + first.lags[k + 1]
    if value != -2894810348:
        raise ArithmeticError("signed control failed")
    ratio = Fraction(90 * first.total**2, 4 * first.norm * first.cap)
    if ratio <= TARGET:
        raise ArithmeticError("ratio too small")
    return ratio


################################################################
def blocks(lags: Sequence[int]) -> list[int]:
    """Report the contributions from lag two on, in blocks as in C10.59."""
    totals = []
    for start in range(2, len(lags), BLOCK):
        stop = min(start + BLOCK, len(lags))
        totals.append(sum(k * abs(lags[k]) for k in range(start, stop)))
    return totals


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the exact moments, rational ratio and intermediate sums."""
    values = read_heights(DATA)
    first = shifted(values)
    ratio = verify(first, squared(values))
    print("Height sum, first lags", sum(values), *first.lags[:2])
    print("Moments", first.total, first.norm, first.cap)
    print("Ratio with cap", ratio)
    print("Weighted sums", *blocks(first.lags))


if __name__ == "__main__":
    main()
