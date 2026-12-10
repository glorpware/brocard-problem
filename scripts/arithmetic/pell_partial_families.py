"""Find partial Pell certificates under T^4 <= N^3 and reproduce R4.18.

Run PYTHONPATH=src python3 scripts/arithmetic/pell_partial_families.py for
the two-method experiment, or append an index to search its partial orders.
"""

# --- Imports --- #
import argparse
from collections.abc import Iterator
from dataclasses import dataclass
from itertools import combinations, count
from math import factorial, gcd, isqrt, prod

from pell_fundamental import fundamental_bounded

from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #
FIRST_INDEX = 4
LAST_CHECKED = 18


# --- Certificates --- #


################################################################
@dataclass(frozen=True)
class Certificate:
    """A positive unit x+z√(Dc²) and its lower and upper block products."""

    c: int
    x: int
    z: int
    lower: int
    upper: int


################################################################
def partial_certificates(n: int) -> Iterator[tuple[tuple[int, ...], Certificate]]:
    """Yield certifying subsets in their own orders, without a coordinate cutoff."""
    if n < FIRST_INDEX:
        raise ValueError("the block test requires n >= 4")
    exponents = {p: factorial_valuation(n, p) for p in primes_up_to(n)}
    exponents[2] -= 2
    blocks = {p: p**e for p, e in exponents.items()}
    kernel = prod(p for p, e in exponents.items() if e % 2)
    target = prod(blocks.values())
    generators: dict[int, tuple[int, int]] = {}
    for size in range(1, len(blocks)):
        for primes in combinations(blocks, size):
            mass = prod(blocks[p] for p in primes)
            if mass**4 > target**3 or mass * (mass + 1) <= target:
                continue
            c = prod(p for p in primes if p == 2 or kernel % p != 0)
            if c not in generators:
                unit, _ = fundamental_bounded(kernel * c**2, None)
                if unit is None:
                    raise ArithmeticError("unbounded Pell search returned no unit")
                generators[c] = unit
            x, z = generators[c]
            lower = prod(blocks[p] for p in primes if x % (4 if p == 2 else p) == 1)
            upper = mass // lower
            oversized = lower * (lower + 1) > target or upper * (upper - 1) > target
            if upper > 1 and oversized:
                yield primes, Certificate(c, x, z, lower, upper)


# --- Independent finite computation --- #


################################################################
def base_generator(kernel: int) -> tuple[int, int]:
    """Find the least scalar by testing (x²-1)/D in the base integer order."""
    for x in count(2):
        square, remainder = divmod(x * x - 1, kernel)
        if remainder == 0:
            y = isqrt(square)
            if y * y == square:
                return x, y
    raise ArithmeticError("unreachable for a positive nonsquare kernel")


################################################################
def certificates_by_base_powers(n: int) -> dict[tuple[int, ...], Certificate]:
    """Recover the small experiment by trial division, unit powers and gcd."""
    if not FIRST_INDEX <= n <= LAST_CHECKED:
        raise ValueError("the reference computation covers 4 through 18")
    target = factorial(n) // 4
    remainder = target
    kernel = 1
    blocks = {}
    for p in range(2, n + 1):
        block = 1
        while remainder % p == 0:
            remainder //= p
            block *= p
        if block > 1:
            blocks[p] = block
            if isqrt(block) ** 2 != block:
                kernel *= p
    x1, y1 = base_generator(kernel)
    height = isqrt(target)
    if height * (height + 1) > target:
        height -= 1
    found = {}
    for mask in range(1, 1 << len(blocks)):
        primes = tuple(p for i, p in enumerate(blocks) if mask & (1 << i))
        mass = prod(blocks[p] for p in primes)
        if mass <= height or mass**4 > target**3:
            continue
        c = prod(p for p in primes if p == 2 or isqrt(blocks[p]) ** 2 == blocks[p])
        x, y = x1, y1
        while y % c != 0:
            x, y = x * x1 + kernel * y * y1, x * y1 + y * x1
        # With even x the tested mass is odd. An odd lift preserves its signs.
        odd_scalar = x if x % 2 else x + mass
        upper = gcd(mass, pow((odd_scalar + 1) // 2, n, mass))
        lower = mass // upper
        if upper > 1 and (lower > height or upper > height + 1):
            found[primes] = Certificate(c, x, y // c, lower, upper)
    return found


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the first certificate at an index or compare the full finite profiles."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=int, nargs="?")
    index = parser.parse_args().index
    if index is not None:
        if index < FIRST_INDEX:
            parser.error("the index must be at least 4")
        first = next(partial_certificates(index), None)
        if first is None:
            print(f"No certifying subset with T^4 <= N^3 at {index}.")
            return
        primes, witness = first
        print(f"primes={primes} c={witness.c:#x} x={witness.x:#x} z={witness.z:#x}")
        print(f"lower={witness.lower:#x} upper={witness.upper:#x}")
        return
    print("index certifying_subsets")
    for n in range(FIRST_INDEX, LAST_CHECKED + 1):
        found = dict(partial_certificates(n))
        if found != certificates_by_base_powers(n):
            raise ArithmeticError(f"partial certificates disagree at n={n}")
        print(n, len(found))


if __name__ == "__main__":
    main()
