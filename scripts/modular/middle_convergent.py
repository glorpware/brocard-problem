"""B8.109 to B8.112 and B8.120. Check the three-denominator test for 1 ≤ U < V.

Run python3 -I scripts/modular/middle_convergent.py from the project repository.
Generate a short certificate by continued fractions, check it without roots,
then compare the entire hit set with direct enumeration of consecutive products.
"""

# --- Imports --- #
from math import gcd, isqrt
from typing import NamedTuple

# --- Configuration --- #
MAX_V = 1499


# --- Types --- #


################################################################
class Window(NamedTuple):
    """Two consecutive columns b/d, a/z and the next digit, as in B8.112."""

    b: int
    d: int
    a: int
    z: int
    digit: int


# --- Integer continued fractions --- #


################################################################
def middle(u: int, v: int) -> Window | None:
    """Find the last denominator with square below v and its two neighbors.

    None means that the last eligible denominator ends a finite expansion.
    Using the integer floor of sqrt(uv) gives exact digits, including when
    the complete quotient has an integer value.
    """
    if not 1 <= u < v:
        raise ValueError("expected 1 ≤ U < V")
    n = u * v
    floor = isqrt(n)
    b, d, a, z = 1, 0, 0, 1
    # The first digit is zero. Invert the fractional part of (sqrt(n)+p)/q
    # after each step. The conjugate gives the next integral denominator.
    p, q = 0, v
    while True:
        q, remainder = divmod(n - p * p, q)
        if remainder or q < 0:
            raise ArithmeticError("invalid complete quotient")
        if not q:
            return None
        digit = (floor + p) // q
        p = digit * q - p
        w = digit * z + d
        if w * w >= v:
            return Window(b, d, a, z, digit)
        b, d, a, z = a, z, digit * a + b, w


################################################################
def denominator_hit(v: int, window: Window) -> bool:
    """Test the denominator identity without using the numerators."""
    w = window.digit * window.z + window.d
    return window.z * (w + window.d) == 2 * v


################################################################
def certify(u: int, v: int, window: Window) -> tuple[int, int]:
    """Check the integer hypotheses of B8.112 and recover the actual factors."""
    b, d, a, z, digit = window
    c, w = digit * a + b, digit * z + d
    if not (1 <= u < v and digit >= 1 and 0 <= d <= z and 1 <= z < w):
        raise ValueError("invalid parameters or denominators")
    if not (0 <= a <= z and 0 <= c < w and abs(a * d - b * z) == 1):
        raise ValueError("invalid numerators or determinant")
    if not z * z < v <= w * w or z * (w + d) != 2 * v:
        raise ValueError("invalid cutoff or denominator sum")
    left = u * w**2 - v * c**2
    right = u * (w + z) ** 2 - v * (c + a) ** 2
    if left * right > 0:
        raise ValueError("outside the interval")
    if digit % 2 or a * (c + b) != 2 * u:
        raise ArithmeticError("invalid digit or numerator sum")
    e, f = a * ((w + d) // 2), z * ((c + b) // 2)
    if abs(e - f) != 1 or e * f != u * v:
        raise ArithmeticError("incorrect neighbor factors")
    return e, f


# --- Independent enumeration and comparison --- #


################################################################
def neighbor_pairs(limit: int) -> set[tuple[int, int]]:
    """Generate all admissible pairs by factoring h(h+1) without square roots."""
    pairs: set[tuple[int, int]] = set()
    # u < v forces h < v and hence h < limit.
    for h in range(1, limit):
        product = h * (h + 1)
        for v in range(h + 1, limit + 1):
            u, remainder = divmod(product, v)
            if not remainder:
                pairs.add((u, v))
    return pairs


################################################################
def verify(limit: int) -> tuple[int, int, int]:
    """Compare both hit sets and count all pairs, hits and hits sharing primes."""
    if limit < 2:
        raise ValueError("limit must be at least two")
    remaining = neighbor_pairs(limit)
    hits = shared = 0
    for v in range(2, limit + 1):
        for u in range(1, v):
            window = middle(u, v)
            if window is None or not denominator_hit(v, window):
                continue
            if (u, v) not in remaining:
                raise ArithmeticError(f"unexpected hit at {(u, v)}")
            certify(u, v, window)
            remaining.remove((u, v))
            hits += 1
            shared += int(gcd(u, v) > 1)
    if remaining:
        raise ArithmeticError(f"missed hit at {min(remaining)}")
    return limit * (limit - 1) // 2, hits, shared


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the exact range and counts after both methods agree."""
    total, hits, shared = verify(MAX_V)
    print(f"1 ≤ U < V ≤ {MAX_V}. Checked {total} pairs by both methods.")
    print(f"{hits} hits, including {shared} with gcd(U,V) > 1.")


if __name__ == "__main__":
    main()
