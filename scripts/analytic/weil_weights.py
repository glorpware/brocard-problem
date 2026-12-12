"""Two exact lower sums for a factorial prime test in Weil's formula."""

# --- Imports --- #
from itertools import pairwise
from math import factorial

# --- Configuration --- #
FIRST = -150
STEPS = 1024
SCALE = 2**80
TAYLOR = 26
COEFFICIENTS = (
    4,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    4,
    4,
    4,
    4,
    4,
    3,
    3,
    3,
    4,
    5,
    6,
    6,
    6,
    6,
    5,
    4,
    2,
    2,
    2,
    3,
    4,
    6,
    8,
    9,
    9,
    7,
    4,
    1,
    -3,
    -6,
    -7,
    -7,
    -4,
    0,
    5,
    11,
    16,
    19,
    20,
    18,
    13,
    6,
    -2,
    -10,
    -17,
    -20,
    -19,
    -14,
    -4,
    9,
    25,
    42,
    58,
    71,
    80,
    83,
    80,
    70,
    54,
    33,
    9,
    -17,
    -42,
    -64,
    -82,
    -94,
    -100,
    -99,
    -91,
    -77,
    -56,
    -30,
    0,
    34,
    68,
    103,
    134,
    159,
    178,
    187,
    188,
    181,
    167,
    149,
    129,
    110,
    94,
    82,
    76,
    73,
    73,
    73,
    70,
    62,
    49,
    29,
    4,
    -26,
    -58,
    -89,
    -115,
    -135,
    -146,
    -147,
    -136,
    -116,
    -85,
    -47,
    -2,
    47,
    100,
    153,
    206,
    259,
    310,
    358,
    405,
    449,
    491,
    531,
    570,
    606,
    642,
    678,
    714,
    753,
    793,
    835,
    877,
    917,
    954,
    982,
    999,
    1000,
    982,
    943,
    882,
    799,
    699,
    587,
    469,
    352,
    244,
    149,
    74,
    19,
    -16,
    -31,
    -32,
    -24,
    -12,
    -1,
    7,
    9,
    7,
    3,
    -2,
    -5,
)


# --- Integer tests --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Keep consistency checks active under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def convolution(g: tuple[int, ...]) -> list[int]:
    """Return nodal values divided by the mesh width, with zero endpoints."""
    values = [0] * (2 * len(g) + 1)
    for i, x in enumerate(g):
        for j, y in enumerate(g):
            values[i + j + 1] += x * y
    return values


################################################################
def direct_node(index: int, g: tuple[int, ...]) -> int:
    """Integrate the product of two step functions on common grid cells."""
    return sum(
        x * g[index - 1 - i] for i, x in enumerate(g) if 0 <= index - 1 - i < len(g)
    )


################################################################
def floor_weight(value: int, low: int, high: int, odd: bool) -> int:
    """Minimize over the exponential enclosure and available character values."""
    if not odd:
        return -high * abs(value)
    return (low if value >= 0 else high) * value


################################################################
def forward(steps: int, g: tuple[int, ...]) -> tuple[int, int]:
    """Enclose the exponential on an entire cell using a recurrence."""
    values = convolution(g)
    denom = 100 * steps
    low = high = SCALE
    # From zero to the first node using 1-r <= exp(-r) <= 1/(1+r).
    for _ in range(-2 * FIRST * steps):
        low = low * (denom - 1) // denom
        high = (high * denom + denom) // (denom + 1)
    result = 0
    for a, b in pairwise(values):
        t = steps * a
        for _ in range(steps):
            # Extend by r=1/denom. Use 1+r <= exp(r) <= 1/(1-r).
            upper = (high * denom + denom - 2) // (denom - 1)
            lower_floor = SCALE**2 // (upper**2)
            upper_floor = SCALE**2 // (low**2)
            odd = lower_floor == upper_floor and lower_floor % 2 == 1
            result += floor_weight(t, low, upper, odd)
            t += b - a
            result += floor_weight(t, low, upper, odd)
            high = upper
            low = low * (denom + 1) // denom
        ensure(t == steps * b, "interpolation")
    return result, 100 * SCALE * steps**2 * sum(x * x for x in g)


################################################################
def exp_bounds(i: int, denom: int) -> tuple[int, int]:
    """Enclose exp(i/denom) by an integer Taylor polynomial and explicit tail."""
    ensure(denom > 0 and abs(i) <= 3 * denom, "Taylor range")
    # Clear the final denominator d^TAYLOR TAYLOR! by Horner's rule.
    power = 1
    total = 1
    for k in range(TAYLOR, 0, -1):
        power *= denom * k
        total = power + i * total
    # The first omitted term times 2 bounds the tail for |x|<=3.
    num = total * SCALE
    delta = (2 * 3 ** (TAYLOR + 1) * SCALE) // factorial(TAYLOR + 1) + 1
    return num // power - delta, (num + power - 1) // power + delta


################################################################
def taylor(steps: int, g: tuple[int, ...]) -> tuple[int, int]:
    """Use direct Taylor bounds and uniform extrema instead of trapezoids."""
    total = 0
    start = FIRST * 2 * steps
    end = (FIRST + len(g)) * 2 * steps
    low, _ = exp_bounds(start, 100 * steps)
    last = -1
    a = b = 0
    for i in range(start, end):
        j, s = divmod(i - start, steps)
        if j != last:
            a = direct_node(j, g)
            b = direct_node(j + 1, g)
            last = j
        left = (steps - s) * a + s * b
        right = (steps - s - 1) * a + (s + 1) * b
        next_low, high = exp_bounds(i + 1, 100 * steps)
        r = (SCALE * SCALE) // (low * low)
        lower = min(left, right)
        if r % 2 and r * high * high <= SCALE * SCALE:
            total += min(low * lower, high * lower)
        else:
            total -= max(abs(left), abs(right)) * high
        low = next_low
    return total, 50 * SCALE * steps**2 * sum(x**2 for x in g)


################################################################
def main() -> None:
    """Report the rational lower bounds using entirely integer arithmetic."""
    for method in (forward, taylor):
        num, den = method(STEPS, COEFFICIENTS)
        print(method.__name__, num, den, 10**7 * num // den)
        ensure(100 * num > 39 * den, "insufficient margin")


if __name__ == "__main__":
    main()
