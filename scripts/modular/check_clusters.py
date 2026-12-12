"""Verify the two Wilson 50-tuples by global CRT and exhaustive subset search.

Run python3 -I scripts/modular/check_clusters.py from the repository root.
Compare the two output lines to those from crosscheck_clusters.py.
"""

# --- Imports --- #
import math
from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cluster_data import CERTIFICATES
else:
    # Resolve the sibling file even in isolated Python, without changing sys.path.
    CERTIFICATES = run_path(str(Path(__file__).with_name("cluster_data.py")))[
        "CERTIFICATES"
    ]

# --- Configuration --- #
SIZE = 50
WIDTHS = {-1: 358, 1: 352}
WHEEL = 8 * 3 * 5 * 7
# Squarefree parts of (g-1)! ((g-1)! + 1) at the four small even gaps.
SMALL_SIGNS = {2: 2, 4: 42, 6: 30, 8: 35}
FILTERS = {-1: (11, 13), 1: (11, 13, 17, 19)}

# -- Reported bit lengths of the master moduli and counts after each sieve -- #
EXPECTED = {-1: (205_890, [55, 4, 0]), 1: (198_337, [28, 14, 6, 6, 0])}


# --- Jacobi symbols and CRT --- #


################################################################
def jacobi(a: int, n: int) -> int:
    """Evaluate the Jacobi symbol by quadratic reciprocity."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("A positive odd denominator is required")
    result = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result *= -1
        if a % 4 == 3 and n % 4 == 3:
            result *= -1
        a, n = n % a, a
    return result if n == 1 else 0


################################################################
def private_part(value: int, other: int) -> int:
    """Remove every prime dividing the complement, including its whole power."""
    if value <= 0 or other <= 0:
        raise ValueError("Expected positive factors")
    divisor = math.gcd(value, other)
    while divisor > 1:
        value //= divisor
        divisor = math.gcd(value, other)
    return value


################################################################
def reconstruct(width: int, base: int, residues: tuple[int, ...]) -> tuple[int, int]:
    """Recover one common representative for all 1,225 Jacobi symbols."""
    if width <= 0 or width % 2 or len(residues) != width // 2:
        raise ValueError("Expected one private residue per even gap")
    values = [math.factorial(d) + 1 for d in range(1, width, 2)]
    master = 8 * math.factorial(width) * math.prod(values)
    moduli = [private_part(f, master // f) for f in values]
    modulus = master // math.prod(moduli)
    representative = base % modulus
    for t, r in zip(residues, moduli, strict=True):
        if math.gcd(r, modulus) != 1:
            raise ArithmeticError("Shared prime in a purported private part")
        representative += modulus * ((t - representative) * pow(modulus, -1, r) % r)
        modulus *= r
    if modulus != master:
        raise ArithmeticError("Incomplete CRT reconstruction")
    return representative, master


################################################################
def check_signs(
    sign: int, offsets: tuple[int, ...], base: int, residues: tuple[int, ...]
) -> tuple[int, int]:
    """Check all affine values are units and each pair has the chosen sign."""
    if sign not in WIDTHS:
        raise ValueError("Unknown Wilson sign")
    if len(offsets) != SIZE or offsets != tuple(sorted(set(offsets))):
        raise ValueError("Expected 50 distinct increasing offsets")
    width = WIDTHS[sign]
    if offsets[-1] - offsets[0] != width:
        raise ValueError("Wrong diameter")
    shift, modulus = reconstruct(width, base, residues)
    if any(shift + h <= 0 or math.gcd(shift + h, modulus) != 1 for h in offsets):
        raise ValueError("Expected positive units throughout the progression")
    pairs = 0
    for left, right in combinations(offsets, 2):
        factorial = math.factorial(right - left - 1)
        w = factorial * (factorial + 1)
        # A Jacobi sign transfers to the progression only if the period divides L.
        if modulus % (8 * w) or jacobi(w, shift + right) != sign:
            raise ArithmeticError(f"Bad Wilson symbol at {left}, {right}")
        pairs += 1
    return pairs, modulus.bit_length()


# --- Diameter obstruction --- #


################################################################
def conflicts(positions: list[int], sign: int) -> list[int]:
    """Encode the larger neighbors permitted by the four small Wilson rules."""
    allowed = []
    for i, p in enumerate(positions):
        # Start with exactly the bits for later locations and remove conflicts.
        mask = (1 << len(positions)) - (2 << i)
        for j in range(i + 1, len(positions)):
            q = positions[j]
            if q - p > max(SMALL_SIGNS):
                break
            if jacobi(SMALL_SIGNS[q - p], q) != sign:
                mask ^= 1 << j
        allowed.append(mask)
    return allowed


################################################################
def surviving_branches(sign: int, start: int, width: int) -> list[int]:
    """Count surviving choices of omitted classes for a given first location."""
    if width < 0 or math.gcd(start, WHEEL) != 1:
        raise ValueError("Expected a nonnegative width and a unit starting point")
    positions = [h for h in range(start, start + width + 1) if math.gcd(h, WHEEL) == 1]
    masks = conflicts(positions, sign)
    primes = FILTERS[sign]
    counts = [0] * (len(primes) + 1)

    ################################################################
    @cache
    def maximum(bits: int) -> int:
        """Find the largest subset by including or omitting the least bit."""
        if not bits:
            return 0
        low = bits & -bits
        left = bits ^ low
        tail = left & masks[low.bit_length() - 1]
        if tail == left:
            return 1 + maximum(left)
        return max(maximum(left), 1 + maximum(tail))

    ################################################################
    def branch(bits: int, index: int) -> None:
        """Count omissions separately even when they leave the same positions."""
        if maximum(bits) < SIZE:
            return
        counts[index] += 1
        if index == len(primes):
            return
        p = primes[index]
        masks_to_remove = [0] * p
        for i, h in enumerate(positions):
            masks_to_remove[h % p] |= 1 << i
        for residue, remove in enumerate(masks_to_remove):
            if residue != start % p:
                branch(bits & ~remove, index + 1)

    # Every candidate set must contain the left endpoint.
    branch(masks[0] | 1, 0)
    maximum.cache_clear()
    return counts


################################################################
def exclude_smaller(sign: int) -> list[int]:
    """Exclude diameter two less, exhausting all positions on the wheel."""
    total = [0] * (len(FILTERS[sign]) + 1)
    for start in range(1, WHEEL):
        if math.gcd(start, WHEEL) == 1:
            counts = surviving_branches(sign, start, WIDTHS[sign] - 2)
            total = [a + b for a, b in zip(total, counts, strict=True)]
    if total[-1]:
        raise ArithmeticError("The chosen conditions do not exclude shorter tuples")
    return total


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify both signs and display the search counts for the lower bounds."""
    if [row[0] for row in CERTIFICATES] != [-1, 1]:
        raise ValueError("Missing or repeated sign")
    for sign, offsets, base, residues in CERTIFICATES:
        pairs, bits = check_signs(sign, offsets, base, residues)
        survivors = exclude_smaller(sign)
        if pairs != math.comb(SIZE, 2) or (bits, survivors) != EXPECTED[sign]:
            raise ArithmeticError(f"Unexpected certificate counts for sign {sign}")
        print(sign, WIDTHS[sign], pairs, bits, survivors)


if __name__ == "__main__":
    main()
