"""Certify factorial abc product comparisons using outward-rounded intervals."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from math import isqrt

SCALE = 10**12
THETA_NUM = 4_000_003
THETA_DEN = 4_000_000


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


@dataclass(frozen=True, slots=True)
class Bounds:
    """Integer endpoints in units of 10^-12."""

    lo: int
    hi: int

    def __add__(self, other: Bounds) -> Bounds:
        """Add intervals by corresponding endpoints."""
        return Bounds(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: Bounds) -> Bounds:
        """Subtract intervals by opposite endpoints."""
        return Bounds(self.lo - other.hi, self.hi - other.lo)

    def times(self, factor: int) -> Bounds:
        """Multiply by a nonnegative integer."""
        require(factor >= 0, "check failed: factor >= 0")
        return Bounds(factor * self.lo, factor * self.hi)


def integer_log(n: int) -> Bounds:
    """Enclose ln(n) by correctly rounded Decimal.ln, including huge exact inputs."""
    with localcontext() as ctx:
        ctx.prec = 48
        y = Decimal(n).ln()
        return Bounds(int(y.next_minus() * SCALE) - 1, int(y.next_plus() * SCALE) + 1)


def log_unit(num: int, den: int) -> Bounds:
    """Enclose log(num/den), 1 <= num/den <= 2, using the atanh series."""
    require(den <= num <= 2 * den, "check failed: den <= num <= 2 * den")
    lo = SCALE * (num - den) // (num + den)
    hi = lo + 1
    low_power, high_power = lo, hi
    low_sum = high_sum = 0
    for j in range(24):
        odd = 2 * j + 1
        low_sum += 2 * low_power // odd
        high_sum += (2 * high_power + odd - 1) // odd
        low_power = low_power * lo * lo // SCALE**2
        high_power = (high_power * hi * hi + SCALE**2 - 1) // SCALE**2
    # z<=1/3, hence 2*sum_{k>=24} z^(2k+1)/(2k+1) <= 9/(4*49*3^49).
    return Bounds(low_sum, high_sum + 1)


LOG_TWO = log_unit(2, 1)


def rational_log(num: int, den: int = 1) -> Bounds:
    """Enclose log of a rational at least one, independent of Decimal."""
    shift = num.bit_length() - den.bit_length()
    if num < den << shift:
        shift -= 1
    require(shift >= 0, "check failed: shift >= 0")
    return LOG_TWO.times(shift) + log_unit(num, den << shift)


def residual(height: Bounds, theta: Bounds, coefficient: int) -> Bounds:
    """Bound L-3 theta-coefficient sqrt(L) log(L) on an interval with L>1."""
    root_lo = isqrt(SCALE * height.lo)
    root_hi = isqrt(SCALE * height.hi) + 1
    log_lo = rational_log(height.lo, SCALE).lo
    log_hi = rational_log(height.hi, SCALE).hi
    penalty = Bounds(
        coefficient * root_lo * log_lo // SCALE,
        (coefficient * root_hi * log_hi + SCALE - 1) // SCALE,
    )
    return height - theta.times(3) - penalty


def admissible(height: Bounds, theta: Bounds) -> bool:
    """Decide the conditional comparison, including the L=700 lower endpoint."""
    if height.hi < 700 * SCALE:
        return True
    require(height.lo >= 700 * SCALE, "check failed: height.lo >= 700 * SCALE")
    gap = residual(height, theta, 8)
    require(gap.lo > 0 or gap.hi < 0, "check failed: gap.lo > 0 or gap.hi < 0")
    return gap.hi < 0


def compare_window() -> int:
    """Check n<=2999 with exact products, then an independent log-sum and sieve."""
    end = 3000
    prime = [True] * end
    for p in range(2, isqrt(end - 1) + 1):
        if prime[p]:
            for multiple in range(p * p, end, p):
                prime[multiple] = False
    factorial = primorial = 1
    height = Bounds(0, 0) - rational_log(4)
    theta = Bounds(0, 0)
    last = 0
    for n in range(2, end):
        factorial *= n
        if prime[n]:
            primorial *= n
        term = rational_log(n)
        height += term
        if all(n % d for d in range(2, isqrt(n) + 1)):
            theta += term
        if n < 4:
            continue
        direct = admissible(integer_log(factorial // 4), integer_log(primorial))
        require(
            direct == admissible(height, theta),
            "check failed: direct == admissible(height, theta)",
        )
        if direct:
            last = n
    return last


def tail(start: int, coefficient: int) -> None:
    """Check the increasing analytic envelope at its lower endpoint."""
    ell = rational_log(start).times(start) - Bounds(
        (start - 1) * SCALE, (start - 1) * SCALE
    )
    ell -= rational_log(4)
    theta_hi = (start * THETA_NUM * SCALE + THETA_DEN - 1) // THETA_DEN
    require(ell.lo > 700 * SCALE, "check failed: ell.lo > 700 * SCALE")
    require(ell.lo > 3 * theta_hi, "check failed: ell.lo > 3 * theta_hi")
    require(
        residual(ell, Bounds(0, theta_hi), coefficient).lo > 0,
        "check failed: residual(ell, Bounds(0, theta_hi), coefficient).lo > 0",
    )


def main() -> None:
    """Verify the endpoint and two weaker family-specific sufficient targets."""
    last = compare_window()
    require(last == 2721, "check failed: last == 2721")
    print(f"Last index permitted by the coefficient-eight comparison: {last}")
    for start, coefficient in [(3000, 8), (110001, 55), (10**9 + 1, 5023)]:
        tail(start, coefficient)
        print(f"All n >= {start} exceed the product-error coefficient {coefficient}")


if __name__ == "__main__":
    main()
