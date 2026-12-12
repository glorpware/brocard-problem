"""Check jet constants, factorial blocks, recovery cutoffs and binary characters.

Run python3 -I scripts/arithmetic/jet_controls.py from the repository root.
Each example prints n, N=n!/4, E, A, B, y, G and E mod G. E and A collect
all even- and odd-exponent blocks respectively. B keeps eligible blocks of E,
and y is the first recovery cutoff with prefix product G among the blocks of A.
"""

# --- Imports --- #
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, prod
from typing import NamedTuple

# --- Configuration --- #
FIRST_JET_INDEX = 63
SUPPORT_PRIME = 67
SUPPORT_COUNT = 19
SUPPORT_SUM = Fraction(269_245_901, 43_701_840)
BLOCK_INDICES = range(4, 301)
CHARACTER_INDICES = range(1, 20_001)
CHARACTERS = tuple(product((0, 1), repeat=2))
LOCAL_PRIME_BOUND = 31
UNIT_BRANCH_START = 8
DYADIC_MODULUS = 2**8
EXAMPLES = (4, 5, 6, 7, 11)

# -- Totals from direct factorial division and an independent floor sum -- #
EXPECTED_CHARACTERS = 80_000
EXPECTED_BLOCKS = 10_384
EXPECTED_LOCAL = 3_148
EXPECTED_UNIT = 3_136
NO_CUTOFF = (10, 48, 49, 54, 78, 79)


# --- Types --- #


################################################################
class Block(NamedTuple):
    """Exponent and remaining unit of N at one prime."""

    exponent: int
    unit: int


################################################################
class Profile(NamedTuple):
    """Products and recovery data, with None for an infinite cutoff."""

    even: int
    odd: int
    eligible: int
    cutoff: int | None
    prefix: int


# --- Valuations and constants --- #


################################################################
def require(condition: bool, label: str) -> None:
    """Keep the finite controls active in optimized Python."""
    if not condition:
        raise ArithmeticError(f"Control failed at {label}")


################################################################
def primes(n: int) -> list[int]:
    """List primes through n by trial division."""
    result = []
    for p in range(2, n + 1):
        if all(p % q for q in range(2, isqrt(p) + 1)):
            result.append(p)
    return result


################################################################
def valuation(x: int, p: int) -> Block:
    """Split a positive integer into a full power of p and its unit."""
    if x <= 0 or p < 2:
        raise ValueError("Expected a positive integer and divisor at least two")
    exponent = 0
    while x % p == 0:
        exponent += 1
        x //= p
    return Block(exponent, x)


################################################################
def valuation_floor(n: int, p: int) -> int:
    """Count the factors of p in n! by summing floors for all powers of p."""
    if n < 0 or p < 2:
        raise ValueError("Expected a nonnegative index and divisor at least two")
    exponent = 0
    while n:
        n //= p
        exponent += n
    return exponent


################################################################
def check_constants() -> None:
    """Check the start of the short-vector bound and the 19-prime support sum."""
    n = FIRST_JET_INDEX
    require(factorial(n) > 4 * n**6 * 16**n, "jet threshold")
    support = primes(SUPPORT_PRIME)
    require(len(support) == SUPPORT_COUNT, "support count")
    # bit_length(p - 1) is ceil(log_2 p), including the exact power p = 2.
    total = sum(Fraction((p - 1).bit_length(), p - 1) for p in support)
    require(total == SUPPORT_SUM < 7, "support sum")


# --- Binary characters --- #


################################################################
def binary_character(n: int, u: int, v: int) -> int:
    """Evaluate the character on the odd part of n! from binary digit triples."""
    digits = [(n >> i) & 1 for i in range(n.bit_length())] + [0, 0]
    phase = 0
    for i in range(len(digits) - 2):
        a, b, c = digits[i : i + 3]
        phase += u * (a * b + c) + (u + v) * (a * c + b * c)
    return -1 if phase % 2 else 1


################################################################
def check_characters() -> None:
    """Compare every binary phase with the running product of stripped factors."""
    unit = 1
    checked = 0
    for n in CHARACTER_INDICES:
        unit = unit * valuation(n, 2).unit % 8
        for u, v in CHARACTERS:
            # The residues 3 and 7 generate the units modulo 8, with 3*7 = 5.
            values = {1: 1, 3: (-1) ** u, 7: (-1) ** v, 5: (-1) ** (u + v)}
            actual = binary_character(n, u, v)
            require(actual == values[unit], f"binary character n={n}, u={u}, v={v}")
            checked += 1
    require(checked == EXPECTED_CHARACTERS, "binary character count")


# --- Local branches and recovery --- #


################################################################
def eligible(p: int, block: Block) -> bool:
    """Test the divisible branch of T²(T²-1)=N by the B8.34 unit criterion."""
    exponent, unit = block
    if exponent % 2:
        return False
    if p == 2:
        return (unit + 1 - pow(2, exponent, 8)) % 8 == 0
    return pow(-unit, (p - 1) // 2, p) == 1


################################################################
def check_local(n: int, value: int, p: int, block: Block, allowed: bool) -> None:
    """Enumerate unit roots modulo 256 at two and p² at each small odd prime."""
    modulus = DYADIC_MODULUS if p == 2 else p * p
    # In the divisible branch e=2v_p(T). Write T=p^(e/2)t and divide by p^e.
    power = pow(p, block.exponent, modulus)
    found = block.exponent % 2 == 0 and any(
        t % p and (t * t * (power * t * t - 1) - block.unit) % modulus == 0
        for t in range(modulus)
    )
    require(found == allowed, f"divisible branch n={n}, p={p}")
    if n >= UNIT_BRANCH_START:
        unit = any(
            t % p and (t * t * (t * t - 1) - value) % modulus == 0
            for t in range(modulus)
        )
        require(unit, f"unit branch n={n}, p={p}")


################################################################
def recovery(even: int, odd: int, blocks: dict[int, Block]) -> tuple[int | None, int]:
    """Find the first strict B8.35 cutoff, retaining G=A if none exists."""
    prefix = 1
    if even < odd + 1:
        return 1, prefix
    for p in sorted(blocks):
        exponent = blocks[p].exponent
        if exponent % 2:
            prefix *= p**exponent
            if even < odd * prefix**2 + prefix:
                return p, prefix
    # Fix: an exhausted list need not satisfy the inequality at its last prime.
    return None, prefix


################################################################
def check_profile(n: int, value: int, blocks: dict[int, Block]) -> Profile:
    """Compare the complete prime-power split with factorial floor sums."""
    require(blocks[2].exponent == n - n.bit_count() - 2, f"binary valuation n={n}")
    even = odd = accepted = 1
    for p, block in blocks.items():
        expected = valuation_floor(n, p) - 2 * (p == 2)
        require(block.exponent == expected, f"valuation n={n}, p={p}")
        power = p**block.exponent
        if block.exponent % 2:
            odd *= power
        else:
            even *= power
        allowed = eligible(p, block)
        if p <= LOCAL_PRIME_BOUND:
            check_local(n, value, p, block, allowed)
        if allowed:
            accepted *= power
    require(even * odd == value, f"full blocks n={n}")
    cutoff, prefix = recovery(even, odd, blocks)
    if cutoff is None:
        require(prefix == odd and even >= odd**3 + odd, f"no cutoff n={n}")
    else:
        require(1 <= cutoff <= n, f"cutoff range n={n}")
        factors = [p for p in blocks if p <= cutoff and blocks[p].exponent % 2]
        expected_prefix = prod(p ** blocks[p].exponent for p in factors)
        require(prefix == expected_prefix, f"prefix n={n}")
        require(even < odd * prefix**2 + prefix, f"cutoff n={n}")
        if cutoff > 1:
            # Fix: dividing by the cutoff assumes it is an odd-exponent jump.
            previous = prod(p ** blocks[p].exponent for p in factors if p < cutoff)
            require(even >= odd * previous**2 + previous, f"minimal cutoff n={n}")
    return Profile(even, odd, accepted, cutoff, prefix)


################################################################
def check_examples(n: int, blocks: dict[int, Block], profile: Profile) -> None:
    """Distinguish a genuine doubled solution from two misleading residues."""
    even, odd, accepted, _, prefix = profile
    if n == 7:
        require((accepted, even, odd, prefix) == (36, 36, 35, 5), "doubled solution")
        require(even % prefix == 1, "doubled residue")
    if n == 6:
        require(blocks[2].unit == 45 and not eligible(2, blocks[2]), "dyadic unit")
        require(even % prefix == 1, "rejected unit with residue one")
    if n == 11:
        require(even % prefix == 9, "residue nine")


# --- Entry point --- #


################################################################
def main() -> None:
    """Check the two finite ranges and print the five example rows."""
    check_constants()
    check_characters()
    total = local = units = 0
    missing = []
    examples = []
    for n in BLOCK_INDICES:
        value = factorial(n) // 4
        blocks = {p: valuation(value, p) for p in primes(n)}
        profile = check_profile(n, value, blocks)
        total += len(blocks)
        small = sum(p <= LOCAL_PRIME_BOUND for p in blocks)
        local += small
        if n >= UNIT_BRANCH_START:
            units += small
        if profile.cutoff is None:
            missing.append(n)
        if n in EXAMPLES:
            check_examples(n, blocks, profile)
            examples.append((n, value, *profile, profile.even % profile.prefix))
    require(total == EXPECTED_BLOCKS, "prime block count")
    require((local, units) == (EXPECTED_LOCAL, EXPECTED_UNIT), "local counts")
    require(tuple(missing) == NO_CUTOFF, "infinite cutoffs")
    for row in examples:
        print(*row)
    print("All checks passed.")


if __name__ == "__main__":
    main()
