"""Exact scalar checks for the mixed T4 interpolation determinant.

Run with uv run --frozen python scripts/arithmetic/mixed_determinant.py.
No lattice or determinant needs to be enumerated. The proof is in
docs/research/T4-mixed-determinant.md.
"""

from fractions import Fraction as F
from math import ceil, factorial, floor

# n lower endpoint, upper endpoint, log upper bound in hundredths,
# bit ceiling on the exponent sum, grid parameter, K, geometry majorant
CASES = (
    (100_000, 140_000, 1185, 63, 150, 1400, 5700),
    (140_000, 10**6, 1382, 63, 180, 2000, 6820),
    (10**6, 10**7, 1612, 74, 400, 9900, 14870),
    (10**7, 10**23, 5300, 74, 1200, 89000, 44200),
)


def require(ok: bool) -> None:
    """Preserve checks even under optimized Python."""
    if not ok:
        raise ArithmeticError("invalid determinant bound")


def exp_partial(x: F) -> F:
    """Lower bound the positive exponential by 201 Taylor terms."""
    require(x > 0)
    return sum((x**k / factorial(k) for k in range(201)), F(0))


def log_lower(x: int) -> F:
    """Lower bound a log by the positive terms of the atanh series."""
    z = F(x - 1, x + 1)
    return sum((2 * z**k / k for k in range(1, 40, 2)), F(0))


def main() -> None:
    """Check the four overlapping determinant estimates with fractions."""
    two, three = F(693, 1000), F(1098, 1000)
    require(log_lower(2) > two and log_lower(3) > three)
    require(exp_partial(F(694, 1000)) > 2)
    require(1415**2 > 2 * 1000**2)
    require(77 * two > 53 and 49 * three > 53)
    require(74 * two > 51 and 47 * three > 51)
    require(154 * two > 106)
    require(exp_partial(F(15)) > 32 * 89000)
    left = 100_000
    for start, stop, hundredths, bits, a, k, g in CASES:
        require(left == start and start < stop)
        left = stop
        height = F(hundredths, 100)
        require(exp_partial(height) > stop)
        require(bits == (63 if stop <= 10**6 else 74))
        ell = 32
        n = k * ell
        r = a + 3
        s = 2 * r
        require(n <= 32 * 89000 and 2 * (r + s) <= k)
        require(a * (2 * a - 1) > (k - 1) * ell)
        require((4 * a) * height + 1 < (start - 200) * two)
        require(g**2 * 36 * n > (ell * s * F(3415, 1000)) ** 2 * r * s)
        lower = F(0)
        for depth, weight, log in (
            (start - 200, 3, two),
            (F(start, 2) - 200, 1, three),
        ):
            penalty = max(F(0), weight * n - depth) ** 2 / F(weight * n)
            term = weight * k * (ell - 1) - penalty
            require(term > 0)
            lower += log * term
        upper = 30 + (k - 1) * (bits - 1) * F(694, 1000) + 2 * k + g * height
        require(floor(lower) > ceil(upper))
        print(start, stop, n, floor(lower), ceil(upper), floor(lower) - ceil(upper))
    require(left == 10**23)


if __name__ == "__main__":
    main()
