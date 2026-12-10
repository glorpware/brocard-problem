"""Check the six-prime mixed-case height and determinant inequalities exactly.

Run uv run --frozen python scripts/arithmetic/six_mixed.py. The separate
binary pair certificates are inputs, not recomputed by these scalar checks.
"""

from fractions import Fraction as F
from math import ceil, factorial, floor

# Endpoints, upper bound for log(right), grid parameter, row count K, geometry.
ROWS = (
    (10**6, 10**7, 17, 501, 10_000, 44_600),
    (10**7, 10**8, 19, 1001, 40_000, 90_000),
    (10**8, 10**30, 70, 2501, 250_000, 220_000),
)


def check(condition: bool) -> None:
    """Fail a comparison even under optimization."""
    if not condition:
        raise ArithmeticError("invalid six-prime bound")


def log_bracket(n: int, terms: int = 64) -> tuple[F, F]:
    """Enclose log(n) by a positive series after binary range reduction."""

    def series(z: F) -> tuple[F, F]:
        partial = sum((2 * z**j / j for j in range(1, 2 * terms, 2)), F(0))
        tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z**2))
        return partial, partial + tail

    k = n.bit_length() - 1
    lo, hi = series(F(n - 2**k, n + 2**k))
    a, b = series(F(1, 3))
    return lo + k * a, hi + k * b


def main() -> None:
    """Verify the exponent boxes, grid ranks, depths, and contradictions."""
    a2, b2 = F(693, 1000), F(694, 1000)
    a3, b3 = F(1098, 1000), F(1099, 1000)
    check(a2 < log_bracket(2)[0] < log_bracket(2)[1] < b2)
    check(a3 < log_bracket(3)[0] < log_bracket(3)[1] < b3)
    check(2450**2 > 6 * 1000**2 and 2237**2 > 5 * 1000**2)
    check(log_bracket(10**30)[1] < 70)
    constant = 30**9 * 6**4 * F(2450, 1000)
    check(3 * constant * 70**5 < 10**30)
    for cap, bound, bits in ((10**6, F(13816, 1000), 78), (10**30, F(70), 90)):
        check(log_bracket(cap)[1] < bound)
        rhs = F(14, 10) * constant * b2 * b3 * bound**4 * (1 + bits * b2)
        check(rhs < 2**bits * a2)
    f = factorial(304)
    check((f & -f).bit_length() - 1 - 2 == 299)
    check(296 + 314 - 2 == 314 + 294)
    check(102 * a2 > 70 and 64 * a3 > 70)
    left = 10**6
    for start, stop, log_m, grid, k, g in ROWS:
        check(left == start < stop and log_bracket(stop)[1] < log_m)
        left = stop
        ell = 50
        n = k * ell
        r = grid + 4
        s = 2 * r
        check(log_bracket(n)[1] < 20 and 2 * (r + s) <= k)
        check(grid * (2 * grid - 1) > (k - 1) * ell)
        check(6 * grid * log_m < (start - 250) * a2)
        check(36 * n * g**2 > (ell * s * F(5237, 1000)) ** 2 * r * s)
        lower = F(0)
        for v, c, weight in ((start - 250, 3, a2), (start // 2 - 250, 1, a3)):
            penalty = F(max(0, c * n - v) ** 2, c * n)
            check(c * k * (ell - 1) > penalty)
            lower += weight * (c * k * (ell - 1) - penalty)
        upper = 40 + 89 * b2 * (k - 1) + 2 * k + g * log_m
        check(floor(lower) > ceil(upper))
        print(start, stop, n, floor(lower), ceil(upper), floor(lower) - ceil(upper))
    check(left == 10**30)


if __name__ == "__main__":
    main()
