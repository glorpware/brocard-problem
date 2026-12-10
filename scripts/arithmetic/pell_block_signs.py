"""R4.13. Compare two bounded searches for Pell witnesses to block allocation.

Run from the repository root with the package installed, or with
PYTHONPATH=src python3 scripts/arithmetic/pell_block_signs.py
"""

# --- Imports --- #
from dataclasses import dataclass
from math import factorial, gcd, isqrt, prod

from pell_fundamental import fundamental_bounded

from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #
FIRST_INDEX = 4
LAST_INDEX = 50
MAX_COEFFICIENT = 1000


# --- Witnesses --- #


################################################################
@dataclass(frozen=True)
class Witness:
    """A nonidentity residue, its two block products, and the capacity verdict."""

    x: int
    z: int
    lower: int
    upper: int
    excludes: bool


################################################################
def scan_coefficients(n: int, limit: int) -> list[Witness]:
    """Try every auxiliary coefficient, orienting each tested block by its sign."""
    exponents = {p: factorial_valuation(n, p) for p in primes_up_to(n)}
    exponents[2] -= 2
    target = prod(p**e for p, e in exponents.items())
    kernel = prod(p for p, e in exponents.items() if e % 2)
    blocks = {p: p**e for p, e in exponents.items() if p == 2 or e % 2}
    tested = prod(blocks.values())
    witnesses = []
    for z in range(1, limit + 1):
        if kernel * z * z == target:
            continue
        square = 1 + 4 * kernel * z * z
        x = isqrt(square)
        if x * x != square:
            continue
        lower = prod(b for p, b in blocks.items() if x % (4 if p == 2 else p) == 1)
        if lower == tested:
            continue
        upper = tested // lower
        excludes = tested * (tested + 1) > target and (
            lower * (lower + 1) > target or upper * (upper - 1) > target
        )
        witnesses.append(Witness(x, z, lower, upper, excludes))
    return witnesses


################################################################
def scan_unit_powers(n: int, limit: int) -> list[Witness]:
    """Generate Pell powers by continued fractions and recover sides by gcd."""
    target = factorial(n) // 4
    remainder = target
    kernel = 1
    for p in range(2, n + 1):
        odd = False
        while remainder % p == 0:
            remainder //= p
            odd = not odd
        if odd:
            kernel *= p
    d = 4 * kernel
    base, _ = fundamental_bounded(d, isqrt(d * limit**2 + 1))
    if base is None:
        return []
    x1, z1 = base
    x, z = x1, z1
    # Raising to this exponent saturates every shared prime to its full block.
    exponent = target.bit_length()
    tested = gcd(target, pow(2 * kernel, exponent, target))
    height = isqrt(target)
    if height * (height + 1) > target:
        height -= 1
    witnesses = []
    while z <= limit:
        lower = gcd(tested, pow((x - 1) // 2, exponent, tested))
        if d * z**2 != 4 * target and lower != tested:
            upper = tested // lower
            excludes = tested > height and (lower > height or upper > height + 1)
            witnesses.append(Witness(x, z, lower, upper, excludes))
        x, z = x * x1 + d * z * z1, x * z1 + z * x1
    return witnesses


# --- Entry point --- #


################################################################
def main() -> None:
    """Compare every record, including empty lists, and print the finite profile."""
    exclusions = []
    witnessed = 0
    print("n witnesses first_x first_z lower upper excludes")
    for n in range(FIRST_INDEX, LAST_INDEX + 1):
        witnesses = scan_coefficients(n, MAX_COEFFICIENT)
        if witnesses != scan_unit_powers(n, MAX_COEFFICIENT):
            raise ArithmeticError(f"independent Pell certificates disagree at n={n}")
        if witnesses:
            witnessed += 1
            first = witnesses[0]
            print(
                n,
                len(witnesses),
                first.x,
                first.z,
                first.lower,
                first.upper,
                first.excludes,
            )
            if any(w.excludes for w in witnesses):
                exclusions.append(n)
    print(f"Indices with a nonidentity witness: {witnessed}")
    print(f"Excluded by block capacity: {exclusions}")


if __name__ == "__main__":
    main()
