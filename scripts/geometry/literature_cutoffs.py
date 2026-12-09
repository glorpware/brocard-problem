"""Verify elementary cutoffs for two explicitly specified extra abc hypotheses."""

from fractions import Fraction
from math import factorial, isqrt

IUT_LAST = 26_380_143_507_842_888_441_252_793_716


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def log_unit_bounds(value: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose log(value) on [1,2] by the atanh series and a geometric tail."""
    t = (value - 1) / (value + 1)
    term = t
    total = Fraction()
    for k in range(50):
        total += 2 * term / (2 * k + 1)
        term *= t * t
    return total, total + 2 * term / (101 * (1 - t * t))


LOG_TWO = log_unit_bounds(Fraction(2))


def log_bounds(n: int) -> tuple[Fraction, Fraction]:
    """Reduce n to a number in [1,2) before bounding log n."""
    shift = n.bit_length() - 1
    lower, upper = log_unit_bounds(Fraction(n, 2**shift))
    return shift * LOG_TWO[0] + lower, shift * LOG_TWO[1] + upper


def baker_cutoffs() -> tuple[list[int], list[int]]:
    """Compare primes through n against both Baker's formula and its power corollary."""
    power_survivors = []
    raw_survivors = []
    primorial = 1
    omega = 0
    for n in range(2, 512):
        if all(n % d for d in range(2, isqrt(n) + 1)):
            primorial *= n
            omega += 1
        if n < 4:
            continue
        f = factorial(n)
        if f**5 >= 4**5 * primorial**17:
            continue
        power_survivors.append(n)
        # Exact necessary inequality b_n<B is equivalent to f<4B(B-1).
        lower, upper = log_bounds(primorial)
        factor = Fraction(6 * primorial, 5 * factorial(omega))
        a = factor * lower**omega
        b = factor * upper**omega
        require(a > 1, "check failed: a > 1")
        require(
            (f < 4 * a * (a - 1)) == (f < 4 * b * (b - 1)),
            "check failed: (f < 4 * a * (a - 1)) == (f < 4 * b * (b - 1))",
        )
        if f < 4 * a * (a - 1):
            raw_survivors.append(n)
    return power_survivors, raw_survivors


def factorial_residual(n: int) -> tuple[Fraction, Fraction]:
    """Enclose log(n!) minus the 2022 product bound's constant-arm logarithm."""
    lower, upper = log_bounds(n)
    coefficient = Fraction(2 * n + 1, 2)
    height = 17 * 10**29
    # Unit-interval trapezoid errors on log(x) have sum below 1/6.
    return (
        coefficient * lower - n - height - 6 * LOG_TWO[1],
        coefficient * upper - n + 1 - height - 6 * LOG_TWO[0],
    )


def main() -> None:
    """Check all claimed comparisons with fresh rational/integer computations."""
    power, raw = baker_cutoffs()
    require(len(power) == 35, "check failed: len(power) == 35")
    require(raw == power, "check failed: raw == power")
    require(max(power) == 47, "check failed: max(power) == 47")
    solutions = [n for n in raw if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1]
    require(solutions == [4, 5, 7], "check failed: solutions == [4, 5, 7]")
    print(f"Baker power corollary: {len(power)} surviving indices, last {power[-1]}")
    print(f"Baker plus raw expression: {len(raw)} indices, last {raw[-1]}")
    print(f"solutions among them: {solutions}")
    left, right = factorial_residual(IUT_LAST), factorial_residual(IUT_LAST + 1)
    require(
        -45 < left[0] <= left[1] < -42, "check failed: -45 < left[0] <= left[1] < -42"
    )
    require(
        20 < right[0] <= right[1] < 24, "check failed: 20 < right[0] <= right[1] < 24"
    )
    print(f"2022 product inequality: last index {IUT_LAST}")


if __name__ == "__main__":
    main()
