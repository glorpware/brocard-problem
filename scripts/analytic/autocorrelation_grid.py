"""Generate and verify the integer premise for the C10.57 kernel ceiling.

Run python3 -I scripts/analytic/autocorrelation_grid.py. All data in the
certificate are integers. Generation uses rounded predictions, but the two
checks make no assumptions about their accuracy or about the construction.
"""

# --- Imports --- #
from collections.abc import Sequence
from dataclasses import dataclass

# --- Configuration --- #

# -- Certificate in C10.57 -- #
Q = 128
RATIO_NUMERATOR = 3243
RATIO_DENOMINATOR = 4000
SIZE = 13_284
ORDER = 528
SCALE = 10**20
MAX_ROW = 3000 * SCALE
MIN_DIAGONAL = 75 * SCALE**2
MAX_ERROR = 10**28

# -- Locations of the first two changes in sign, measured in grid steps -- #
FIRST = 190873 * Q * SCALE // 100000
SECOND = 21384 * Q * SCALE // 10000


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Bounds:
    """Extrema of the three tested integer expressions."""

    largest_row: int
    smallest_diagonal: int
    largest_error: int


# --- Construction --- #


################################################################
def choose_lag(k: int, prediction: int) -> int:
    """Join two choices of box endpoints and then clip the prediction."""
    radius = k * SCALE // Q
    for point, sign in ((FIRST, 1), (SECOND, -1)):
        distance = point - k * SCALE
        if 2 * distance >= -SCALE:
            ramp = 2 * radius * distance // SCALE
            return -SCALE + sign * min(radius, ramp)
    return min(-SCALE + radius, max(prediction, -SCALE - radius))


################################################################
def generate() -> tuple[list[int], list[list[int]]]:
    """Build the lags and the corrections in the lower triangle."""
    diagonal = (Q * RATIO_NUMERATOR - RATIO_DENOMINATOR) * SCALE // RATIO_DENOMINATOR
    lags = [diagonal]
    rows: list[list[int]] = [[]]
    pivot = diagonal
    for k in range(1, SIZE):
        row = rows[-1]
        # Exclude the diagonal. The last row needs only the most recent ORDER lags.
        values = lags[k - len(row) : k]
        prediction = sum(a * b for a, b in zip(row, reversed(values), strict=True))
        prediction //= SCALE
        if k > ORDER:
            lags.append(prediction)
            continue
        lag = choose_lag(k, prediction)
        lags.append(lag)
        correction = (lag - prediction) * SCALE // pivot
        pairs = zip(row, reversed(row), strict=True)
        new_row = [a - correction * b // SCALE for a, b in pairs]
        rows.append([*new_row, correction])
        pivot -= correction * (lag - prediction) // SCALE
    return lags, rows


# --- Direct residuals --- #


################################################################
def direct(lags: Sequence[int], row: Sequence[int], count: int) -> list[int]:
    """Form the C10.57 dot products for one row, including the diagonal."""
    result = []
    for t in range(count):
        loss = sum(f * lags[abs(t - j)] for j, f in enumerate(row, 1))
        result.append(SCALE * lags[t] - loss)
    return result


# --- Independent polynomial products --- #


################################################################
def bias(length: int, width: int) -> int:
    """Give each base digit a half-base offset to handle negative values."""
    half = 1 << (8 * width - 1)
    return int.from_bytes(half.to_bytes(width, "little") * length, "little")


################################################################
def pack(coefficients: Sequence[int], width: int) -> int:
    """Evaluate a signed integer polynomial at base 2^(8 width)."""
    half = 1 << (8 * width - 1)
    raw = b"".join((x + half).to_bytes(width, "little") for x in coefficients)
    return int.from_bytes(raw, "little") - bias(len(coefficients), width)


################################################################
def polynomial(lags: Sequence[int], row: Sequence[int], count: int) -> list[int]:
    """Read all the residuals off one product of two packed polynomials."""
    offset = len(row)
    left = [SCALE, *(-f for f in row)]
    right = [*reversed(lags[1 : offset + 1]), *lags[:count]]
    # The width covers the inputs and all convolution coefficients strictly.
    norm = sum(map(abs, left))
    limit = norm * max(1, max(map(abs, right)))
    width = ((2 * limit).bit_length() + 7) // 8
    half = 1 << (8 * width - 1)
    size = len(left) + len(right) - 1
    product = pack(left, width) * pack(right, width)
    raw = (product + bias(size, width)).to_bytes(size * width, "little")
    result = []
    for i in range(offset, offset + count):
        block = raw[i * width : (i + 1) * width]
        result.append(int.from_bytes(block, "little") - half)
    return result


# --- Certificate checks --- #


################################################################
def check_lags(lags: Sequence[int]) -> None:
    """Test the grid size, diagonal and every lag against the box in C10.57."""
    if len(lags) != SIZE or SIZE * RATIO_DENOMINATOR < RATIO_NUMERATOR * Q**2:
        raise ValueError("wrong grid size")
    if (lags[0] + SCALE) * RATIO_DENOMINATOR != SCALE * Q * RATIO_NUMERATOR:
        raise ValueError("wrong diagonal")
    for k, z in enumerate(lags[1:], 1):
        if Q * abs(SCALE + z) > k * SCALE:
            raise ArithmeticError(f"lag {k} outside box")


################################################################
def check_intervals(lags: Sequence[int]) -> None:
    """Independently compare lags to explicit integer interval endpoints."""
    if lags[0] != 102776 * (SCALE // 1000):
        raise ValueError("incorrect initial lag")
    cell = SCALE // Q
    for k in range(1, len(lags)):
        if not -(Q + k) * cell <= lags[k] <= (k - Q) * cell:
            raise ArithmeticError(f"interval violation at {k}")


################################################################
def verify(lags: Sequence[int], rows: Sequence[Sequence[int]]) -> Bounds:
    """Check all row bounds and compare every residual by two exact methods."""
    check_lags(lags)
    check_intervals(lags)
    if len(rows) != ORDER + 1:
        raise ValueError("wrong number of rows")
    sizes = []
    pivots = []
    errors = []
    for i, row in enumerate(rows):
        if len(row) != i:
            raise ValueError(f"wrong length of row {i}")
        size = SCALE + sum(map(abs, row))
        negative = sum(f for f in row if f < 0)
        if size != SCALE + sum(row) - 2 * negative:
            raise ArithmeticError(f"row norms disagree at {i}")
        if size > MAX_ROW:
            raise ArithmeticError(f"row norm too large at {i}")
        # Translations reuse the last row. Only the lag increases.
        count = SIZE if i == ORDER else i + 1
        values = direct(lags, row, count)
        if values != polynomial(lags, row, count):
            raise ArithmeticError(f"residual methods disagree at row {i}")
        pivot = values[0]
        error = max(map(abs, values[1:]), default=0)
        if pivot < MIN_DIAGONAL:
            raise ArithmeticError(f"small pivot at row {i}")
        if error > MAX_ERROR:
            raise ArithmeticError(f"large residual at row {i}")
        sizes.append(size)
        pivots.append(pivot)
        errors.append(error)
    return Bounds(max(sizes), min(pivots), max(errors))


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the verified finite inputs, in the integer units of C10.57."""
    lags, rows = generate()
    print(f"Checked {SIZE} lags, rows 0 through {ORDER}", verify(lags, rows))


if __name__ == "__main__":
    main()
