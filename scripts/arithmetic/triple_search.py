"""Compare cyclic reconstruction with exhaustive full-unit assignments."""

# --- Imports --- #
from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

# --- Configuration --- #
LAST = 8192
type Pair = tuple[int, int]


# --- Quotient and rational reconstruction --- #


################################################################
def quotients(loss: int) -> Iterator[int]:
    """Use h d³ = -1 modulo B for d at least B, when h is below B."""
    square = loss * loss
    yield from range(2, loss)
    for z in range(1, loss):
        if gcd(z, loss) > 1:
            continue
        h = -pow(z, -3, loss) % loss
        low = max(loss, square // (h + 1) + 1)
        high = (square - 1) // h
        yield from range(low + (z - low) % loss, high + 1, loss)


################################################################
def by_quotient(loss: int) -> set[Pair]:
    """Recover the gain and agreement from the quotient of 1+C B² by G."""
    square = loss * loss
    found: set[Pair] = set()
    for d in quotients(loss):
        h, r = divmod(square, d)
        if not r or (loss * d - 1) % r:
            continue
        common = (loss * d - 1) // r
        gain = loss + common * h
        if not (common > loss and 4 * loss < gain < square * loss):
            continue
        if (1 + common * gain**2) % loss:
            continue
        if (1 + common * square) % gain:
            raise ArithmeticError("quotient is not exact")
        if gcd(loss, common * gain) == gcd(gain, common) == 1:
            found.add((gain, common))
    return found


################################################################
def predecessor(num: int, den: int, limit: int) -> Pair:
    """Find the preceding rational of bounded denominator by mediant runs."""
    if not 0 < num < den or limit < 1:
        raise ValueError("invalid bracket")
    a, b, c, d = 0, 1, 1, 1
    while b + d <= limit:
        left, right = b * num - a * den, c * den - d * num
        if left > right:
            steps = (limit - b) // d
            if right:
                steps = min(steps, (left - 1) // right)
            a, b = a + steps * c, b + steps * d
        else:
            steps = min((limit - d) // b, right // left)
            c, d = c + steps * a, d + steps * b
    return a, b


################################################################
def obstruction(loss: int, gain: int, common: int) -> str:
    """Return the first failure of the necessary cyclic tests."""
    h = (gain - loss) // common
    r = (loss**3 - h) // gain
    residue = (r**2 * pow(h, -1, loss**2)) % loss**2
    k, d = predecessor(residue, loss**2, isqrt(loss - 1))
    s = residue * d - k * loss**2
    if not 0 < s <= loss * d:
        return "interval"
    total = Fraction(s, d * loss) - Fraction(1, gain * loss * common)
    disc = total**2 - 4 * Fraction(loss, gain)
    if disc < 0:
        return "negative"
    if (
        isqrt(disc.numerator * disc.denominator) ** 2
        != disc.numerator * disc.denominator
    ):
        return "irrational"
    return "unresolved"


# --- Direct enumeration --- #


################################################################
def parameters(loss: int) -> Iterator[Pair]:
    """Use the residue of G and the smaller of h and r to bound the search."""
    square = loss**2
    cube = loss**3
    for j in range(1, loss):
        if gcd(j, loss) > 1:
            continue
        h0 = -(j**3) % loss
        r0 = j**2 % loss
        start = r0 + loss * (((square - r0) * pow(loss, -1, h0)) % h0)
        for r in range(start, (square - 1) // h0 + 1, loss * h0):
            yield h0, r
        start = h0 + loss * (((cube - h0) * pow(loss, -1, r0)) % r0)
        if start < loss:
            start += loss * r0
        for h in range(start, (square - 1) // r0 + 1, loss * r0):
            yield h, r0


################################################################
def by_remainder(loss: int) -> set[Pair]:
    """Independently enumerate r and h from rG+h=B³ and the size bounds."""
    cube = loss**3
    found: set[Pair] = set()
    for h, r in parameters(loss):
        gain, remainder = divmod(cube - h, r)
        if remainder or gain <= 4 * loss or gain >= cube or (gain - loss) % h:
            continue
        common = (gain - loss) // h
        if common <= loss or gcd(gain, loss) > 1:
            continue
        if gcd(common, gain * loss) > 1:
            continue
        if (1 + common * (gain - loss) ** 2) % (gain * loss) == 0:
            found.add((gain, common))
    return found


################################################################
def powers(n: int) -> tuple[int, ...]:
    """Split an integer into maximal powers of its distinct prime divisors."""
    divisor = 2
    factors: list[int] = []
    while divisor * divisor <= n:
        term = 1
        while n % divisor == 0:
            term *= divisor
            n //= divisor
        if term > 1:
            factors.append(term)
        divisor += 1 if divisor == 2 else 2
    if n > 1:
        factors.append(n)
    return tuple(factors)


################################################################
def matches(target: int, total: int, b: int) -> bool:
    """Test the target separately on the zero and one coordinates."""
    a = total // b
    return (b - target) % a == 0 and (a * target + 1) % b == 0


################################################################
def direct(loss: int, gain: int, common: int) -> tuple[int, int]:
    """Enumerate assignments after splitting all three factors into prime powers."""
    total = gain * loss * common
    fixed = powers(common)
    moving = powers(loss) + powers(gain)
    if prod(fixed) != common or prod(moving) != loss * gain:
        raise ArithmeticError("factorization")
    options = [prod(choice) for choice in product(*[(1, p) for p in moving])]
    tested = hits = 0
    for bits in product(range(3), repeat=len(fixed)):
        paired = list(zip(fixed, bits, strict=True))
        u = prod(p for p, bit in paired if bit == 1)
        v = prod(p for p, bit in paired if bit == 2)
        low, high = loss * u, gain * u
        other = total // low
        target = low - other * pow(other, -2, low)
        if not matches(target, total, low) or not matches(target, total, high):
            raise ArithmeticError("invalid extreme pair")
        for choice in options:
            middle = v * choice
            if low < middle < high:
                tested += 1
                hits += int(matches(target, total, middle))
    return tested, hits


# --- Entry point --- #


################################################################
def main() -> None:
    """Reject any survivor, disagreement or empty test."""
    failures: Counter[str] = Counter()
    tested = 0
    for loss in range(2, LAST + 1):
        pairs = by_quotient(loss)
        if pairs != by_remainder(loss):
            raise ArithmeticError(f"different extreme data at {loss}")
        for gain, common in sorted(pairs):
            reason = obstruction(loss, gain, common)
            checks, hits = direct(loss, gain, common)
            if reason == "unresolved" or hits:
                raise ArithmeticError((loss, gain, common, reason, hits))
            tested += checks
            failures[reason] += 1
        if not loss % 128:
            print("through", loss, failures.total(), tested, flush=True)
    if not tested or not failures.total():
        raise ArithmeticError("vacuous search")
    print("loss limit, pairs, middle tests", LAST, failures.total(), tested)
    print("cyclic exclusions", sorted(failures.items()))


if __name__ == "__main__":
    main()
