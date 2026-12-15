"""B8.121 to B8.127. Cross-check the partial-power optimization and lifts.

Run python3 -I scripts/modular/partial_power_check.py from the project repository.
The optimization uses exact rational comparisons. The lifting checks construct
both orientations of known consecutive products and test every divisor split.
"""

# --- Imports --- #
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from typing import NamedTuple

# --- Configuration --- #
PRIMES = (2, 3, 5, 7, 11)
MAX_EXPONENTS = (5, 4, 3, 2, 2)
LAST_NEIGHBOR = 500
DEPTHS = (1, 2, 3, 4)


# --- Types --- #
Powers = tuple[int, ...]
Choices = tuple[Powers, ...]
Pair = tuple[int, int]


################################################################
class Optimum(NamedTuple):
    """Record the best ratio and a choice of prime powers attaining it."""

    ratio: Fraction
    powers: Powers


# --- Threshold optimization --- #


################################################################
def optimize(choices: Choices, budget: int) -> Optimum:
    """Find an optimum by scanning only thresholds in the allowed power lists."""
    if not 0 <= budget <= len(choices):
        raise ValueError("budget must be between zero and the number of blocks")
    thresholds = {1}
    for family in choices:
        if not family or family[0] != 1 or any(x < 1 for x in family):
            raise ValueError("each power list must be positive and start at one")
        thresholds.update(family)
    best = Optimum(Fraction(1), (1,) * len(choices))
    for threshold in sorted(thresholds):
        terms: list[int] = []
        score = Fraction(1, threshold ** (2 * budget))
        for family in choices:
            # Compare the two sides of the threshold before selecting a power.
            candidates = (
                (min(Fraction(x), Fraction(threshold**2, x)), x) for x in family
            )
            value, chosen = max(candidates)
            score *= value
            terms.append(chosen)
        if score > best.ratio:
            best = Optimum(score, tuple(terms))
    return best


################################################################
def score_selection(powers: Powers, budget: int) -> Fraction:
    """Independently charge the largest powers in a given selection."""
    z = prod(sorted(powers, reverse=True)[:budget])
    return Fraction(prod(powers), z * z)


################################################################
def check_choices(choices: Choices, budget: int) -> None:
    """Check the threshold result and the two cap bounds by enumeration."""
    best = optimize(choices, budget)
    if len(best.powers) != len(choices):
        raise ArithmeticError("wrong selection length")
    for x, family in zip(best.powers, choices, strict=True):
        if x not in family:
            raise ArithmeticError("unavailable power")
    if score_selection(best.powers, budget) != best.ratio:
        raise ArithmeticError("selection does not attain the score")
    direct = max(score_selection(xs, budget) for xs in product(*choices))
    if best.ratio != direct:
        raise ArithmeticError("wrong optimum")
    if budget == 0 or 2 * budget > len(choices):
        return
    ordered = sorted(choices, key=max, reverse=True)
    top = ordered[: 2 * budget]
    threshold = max(top[-1])
    tail = tuple(map(max, ordered[2 * budget :]))
    capped = []
    rounding = 1
    for powers in top:
        capped.append(max(x for x in powers if x <= threshold))
        rounding *= powers[1]
    lower = Fraction(prod(tail), rounding)
    if (
        not lower
        <= score_selection(tuple(capped) + tail, budget)
        <= direct
        <= prod(tail)
    ):
        raise ArithmeticError("cap estimate failed")


################################################################
def check_grid() -> int:
    """Compare every budget for the fixed grid of prime powers."""
    cases = 0
    for exponents in product(*(range(1, e + 1) for e in MAX_EXPONENTS)):
        choices = []
        for p, exponent in zip(PRIMES, exponents, strict=True):
            choices.append(tuple(p**j for j in range(exponent + 1)))
        for budget in range(len(choices) + 1):
            check_choices(tuple(choices), budget)
            cases += 1
    return cases


# --- Lift and recovery --- #


################################################################
def combine(u: int, v: int, left: Pair, right: Pair) -> Pair:
    """Multiply two integral pairs in the quadratic order of B8.126."""
    x, y = left
    a, b = right
    return v * x * a + u * y * b, v * (x * b + y * a) - y * b


################################################################
def power_pair(u: int, v: int, depth: int, *, reduced: bool) -> Pair:
    """Use left-to-right binary powering, keeping the leading bit implicit."""
    if u <= 0 or v <= 1 or depth < 1:
        raise ValueError("expected U > 0, V > 1, depth ≥ 1")
    modulus = v**depth
    base = (0, 1)
    pair = base
    for bit in bin(depth + 1)[3:]:
        pair = combine(u, v, pair, pair)
        if reduced:
            pair = pair[0] % modulus, pair[1] % modulus
        if bit == "1":
            pair = combine(u, v, pair, base)
            if reduced:
                pair = pair[0] % modulus, pair[1] % modulus
    return pair


################################################################
def residue(u: int, v: int, depth: int) -> int:
    """Compute the lift with a single inversion of the unit coordinate."""
    x, y = power_pair(u, v, depth, reduced=True)
    modulus: int = v**depth
    return x * pow(y, -1, modulus) % modulus


################################################################
def max_denominator(u: int, v: int, depth: int, *, rounded: bool) -> int:
    """Find the last passing Z, optionally rounding the numerator bound down."""
    r = isqrt(u * v) + 1
    power = v**depth
    lower, upper = 0, isqrt(v) + 1
    while upper > lower + 1:
        mid = (lower + upper) // 2
        numerator = r * mid
        if rounded:
            numerator -= numerator % v
        if 2 * numerator * mid ** (2 * depth + 1) < v * power:
            lower = mid
        else:
            upper = mid
    return lower


################################################################
def recover(u: int, v: int, depth: int, *, rounded: bool = True) -> Pair | None:
    """Recover the signed reduced slope (b,z) from U,V and the depth only."""
    lifted = residue(u, v, depth)
    modulus = v**depth
    bound = max_denominator(u, v, depth, rounded=rounded)
    max_x = bound ** (depth + 1)
    max_b = (isqrt(u * v) + 1) * bound // v
    max_y = max_b * bound**depth
    # The convergent numerator t and denominator x encode the small
    # residual y = lifted*x - modulus*t, even for nonunit residues.
    numerator, denominator = lifted, modulus
    old_t, old_x, t, x = 0, 1, 1, 0
    while denominator:
        digit, remainder = divmod(numerator, denominator)
        numerator, denominator = denominator, remainder
        old_t, t = t, digit * t + old_t
        old_x, x = x, digit * x + old_x
        if x > max_x:
            break
        y = lifted * x - modulus * t
        if not 0 < abs(y) <= max_y:
            continue
        common = gcd(x, y)
        z, b = x // common, y // common
        if z > bound or abs(b) > max_b or v % z or u % b:
            continue
        if v * b * b - u * z * z == b * z:
            return b, z
    return None


# --- Independent arithmetic checks --- #


################################################################
def prime_divisors(value: int) -> list[int]:
    """Extract distinct prime factors by trial division on the small cofactors."""
    factors = []
    p = 2
    while p * p <= value:
        if value % p == 0:
            factors.append(p)
            while value % p == 0:
                value //= p
        p += 1
    if value > 1:
        factors.append(value)
    return factors


################################################################
def valuation(value: int, p: int) -> int:
    """Count the exact multiplicity by repeated division."""
    if not value or p <= 1:
        raise ValueError("valuation needs a nonzero value and a base above one")
    exponent = 0
    while value % p == 0:
        exponent += 1
        value //= p
    return exponent


################################################################
def check_lift(u: int, v: int, depth: int) -> tuple[int, Pair]:
    """Compare the original recurrence with the reduced and integral pair."""
    modulus = v**depth
    slow = 0
    for _ in range(depth):
        slow = (v * slow**2 - u) % modulus
    if slow != residue(u, v, depth):
        raise ArithmeticError("binary lift differs from recurrence")
    x, y = power_pair(u, v, depth, reduced=False)
    if gcd(y, v) != 1 or (slow * y - x) % modulus:
        raise ArithmeticError("nonunit denominator or wrong reduction")
    if v * x**2 - x * y - u * y**2 != modulus * (-u) ** (depth + 1):
        raise ArithmeticError("wrong integral error")
    return slow, (x, y)


################################################################
def check_split(h: int, v: int, depth: int) -> tuple[int, int, int, int]:
    """Check both assignments, their errors, and the guaranteed recovery."""
    u = h * (h + 1) // v
    slow, (x, y) = check_lift(u, v, depth)
    strict = rounded = None
    for d, e in ((h, h + 1), (h + 1, h)):
        z = gcd(d, v)
        q = gcd(e, v)
        b = (e - d) * (e // q)
        if (b - slow * z) % (q**depth):
            raise ArithmeticError("original lift fails at an exact split")
        for p in prime_divisors(q):
            target = depth * valuation(v, p) + (depth + 1) * valuation(u, p)
            if valuation(b * y - x * z, p) != target:
                raise ArithmeticError("wrong valuation in the integral pair")
        if v ** (depth + 1) > 2 * (h + 1) * z ** (2 * depth + 2):
            if strict is not None:
                raise ArithmeticError("ambiguous assignment")
            strict = b, z
        height = (h + 1) * z // v
        if v**depth > 2 * height * z ** (2 * depth + 1):
            if rounded is not None:
                raise ArithmeticError("ambiguous rounded assignment")
            rounded = b, z
    if recover(u, v, depth, rounded=False) != strict:
        raise ArithmeticError(f"recovery failed at {(h, v, depth)}")
    if recover(u, v, depth) != rounded:
        raise ArithmeticError(f"rounded recovery failed at {(h, v, depth)}")
    first = int(strict is not None)
    second = int(rounded is not None)
    shared = int(gcd(slow, v) > 1)
    return first, first * shared, second, second * shared


################################################################
def check_neighbors(last: int) -> tuple[int, int, int, int, int]:
    """Cover every divisor V > 1 of every h(h+1), including square divisors."""
    count = recovered = nonunit = rounded = rounded_nonunit = 0
    for h in range(1, last + 1):
        n = h * (h + 1)
        # h is exactly floor(sqrt(n)), so each divisor pair occurs once.
        for divisor in range(1, h + 1):
            if n % divisor:
                continue
            for v in (divisor, n // divisor):
                if v == 1:
                    continue
                for depth in DEPTHS:
                    hit, shared, extra, extra_shared = check_split(h, v, depth)
                    recovered += hit
                    nonunit += shared
                    rounded += extra
                    rounded_nonunit += extra_shared
                    count += 2
    return count, recovered, nonunit, rounded, rounded_nonunit


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the exact comparison counts only after all checks succeed."""
    cases = check_grid()
    print(f"{cases} exponent and budget choices match exhaustive optimization.")
    count, recovered, nonunit, rounded, rounded_nonunit = check_neighbors(LAST_NEIGHBOR)
    print(f"{count} oriented lifts, {recovered} recoveries, {nonunit} nonunit.")
    print(f"With rounding, {rounded} recoveries, {rounded_nonunit} nonunit.")


if __name__ == "__main__":
    main()
