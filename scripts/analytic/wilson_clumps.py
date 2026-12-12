"""Replay the finite examples in the Wilson run law.

Run python3 -I scripts/analytic/wilson_clumps.py from the repository root.
The positions i = 1,...,J correspond to n = p-1-i. Each maximal minus run
of length h+r >= h contributes one site (i,r) at its first position. Zero
symbols break runs. The fair-sign counts are a separate finite comparison.
The k bins count primes or binary words with k clumps, starting at k = 0.
The r and i bins count individual clumps, starting at r = 0 and i = 1.
Divide the binary word counts by 2**J for the fair-sign probabilities.
"""

# --- Imports --- #
from collections import Counter
from fractions import Fraction
from itertools import groupby
from math import comb, factorial, isqrt
from typing import NamedTuple

# --- Configuration --- #
X = 10_000
# (J, b) with h = floor(log2 J) + b. Include both sides of each phase reset.
WINDOWS = (
    (8, 0),
    (12, 0),
    (15, 0),
    (16, -1),
    (16, 0),
    (16, 1),
    (24, 0),
    (31, 0),
    (32, 0),
)

# --- Types --- #
type Site = tuple[int, int]


################################################################
class Census(NamedTuple):
    """Prime frequencies by clump count, site multiplicities and all h-words."""

    frequencies: Counter[int]
    sites: Counter[Site]
    overlapping_words: int


# --- Prime sample --- #


################################################################
def sieve(x: int) -> list[int]:
    """Enumerate primes in [x,2x) by crossing off multiples."""
    limit = 2 * x
    prime = [True] * limit
    for divisor in range(2, isqrt(limit - 1) + 1):
        if prime[divisor]:
            for multiple in range(divisor**2, limit, divisor):
                prime[multiple] = False
    return [p for p in range(x, limit) if prime[p]]


################################################################
def factorial_word(p: int, width: int) -> str:
    """Look up each n!+1 in a table of squares, then reverse to increasing i."""
    symbols = ["-"] * p
    symbols[0] = "0"
    for root in range(1, p // 2 + 1):
        symbols[root * root % p] = "+"

    first = p - 1 - width
    value = 1
    signs = []
    for n in range(p - 1):
        if n >= first:
            signs.append(symbols[(value + 1) % p])
        value = value * (n + 1) % p
    return "".join(reversed(signs))


################################################################
def wilson_word(p: int, width: int) -> str:
    """Apply Euler's criterion to the reflected rows i! (i! - (-1)^i)."""
    symbols = {0: "0", 1: "+", p - 1: "-"}
    signs = []
    for i in range(1, width + 1):
        value = factorial(i)
        row = value * (value - (-1) ** i)
        signs.append(symbols[pow(row, (p - 1) // 2, p)])
    return "".join(signs)


################################################################
def checked_words(x: int, width: int) -> dict[int, str]:
    """Check every prime and every symbol, including zeros, before counting."""
    if x < 3 or not 1 <= width < x:
        raise ValueError("Require X >= 3 and 1 <= J < X")
    primes = sieve(x)
    trial = []
    for n in range(x, 2 * x):
        if all(n % d for d in range(2, isqrt(n) + 1)):
            trial.append(n)
    if primes != trial:
        raise ArithmeticError(f"Prime lists disagree for X={x}")

    words = {}
    for p in primes:
        word = factorial_word(p, width)
        if len(word) != width or word != wilson_word(p, width):
            raise ArithmeticError(f"Wilson symbols disagree at p={p}, J={width}")
        words[p] = word
    return words


# --- Clumps --- #


################################################################
def parse_runs(word: str, h: int) -> list[Site]:
    """Group consecutive equal symbols, retaining maximal long minus runs."""
    start = 1
    sites = []
    for sign, block in groupby(word):
        length = sum(1 for _ in block)
        if sign == "-" and length >= h:
            sites.append((start, length - h))
        start += length
    return sites


################################################################
def enumerate_sites(word: str, h: int) -> list[Site]:
    """Test every possible marked interval against its two neighbors."""
    # Padding makes a run touching either edge maximal on that side.
    padded = "+" + word + "+"
    sites = []
    for i in range(1, len(word) - h + 2):
        if padded[i - 1] == "-":
            continue
        for end in range(i + h, len(word) + 2):
            if padded[end] != "-" and padded[i:end] == "-" * (end - i):
                sites.append((i, end - i - h))
    return sites


################################################################
def census(words: dict[int, str], width: int, h: int) -> Census:
    """Cross-check the full configuration at each prime before aggregation."""
    if not 1 <= h <= width or any(len(word) < width for word in words.values()):
        raise ValueError("Require 1 <= h <= J and J available symbols")
    frequencies: Counter[int] = Counter()
    sites: Counter[Site] = Counter()
    overlapping = 0
    pattern = "-" * h
    for p, full_word in words.items():
        word = full_word[:width]
        marks = parse_runs(word, h)
        if marks != enumerate_sites(word, h):
            raise ArithmeticError(f"Marked runs disagree at p={p}, J={width}, h={h}")
        frequencies[len(marks)] += 1
        sites.update(marks)
        overlapping += sum(word.startswith(pattern, i) for i in range(width))

    # A run of length h+r gives one clump but r+1 overlapping h-words.
    if overlapping != sum((r + 1) * count for (_, r), count in sites.items()):
        raise ArithmeticError(f"Overlapping word count disagrees for J={width}, h={h}")
    return Census(frequencies, sites, overlapping)


# --- Independent fair signs --- #


################################################################
def fair_counts(width: int, h: int) -> Counter[int]:
    """Count binary words by clumps, tracking the trailing minus length up to h."""
    states = Counter({(0, 0): 1})
    for _ in range(width):
        following: Counter[tuple[int, int]] = Counter()
        for (suffix, runs), count in states.items():
            following[0, runs] += count
            reached = int(suffix + 1 == h)
            following[min(h, suffix + 1), runs + reached] += count
        states = following
    frequencies: Counter[int] = Counter()
    for (_, runs), count in states.items():
        frequencies[runs] += count
    return frequencies


################################################################
def gap_counts(width: int, h: int) -> Counter[int]:
    """Recover the same frequencies by counting chosen subsets of long gaps."""
    # With q pluses, select k of the q+1 gaps for h compulsory minuses.
    # Deleting these leaves an arbitrary word of width-kh with q pluses.
    # A word with t long gaps is counted binom(t,k) times. Invert downwards.
    frequencies: Counter[int] = Counter()
    for k in reversed(range(width // h + 1)):
        remaining = width - k * h
        chosen = sum(comb(q + 1, k) * comb(remaining, q) for q in range(remaining + 1))
        larger = sum(comb(t, k) * count for t, count in frequencies.items())
        if chosen != larger:
            frequencies[k] = chosen - larger
    return frequencies


# --- Output --- #


################################################################
def histogram(counts: Counter[int], first: int = 0) -> tuple[int, ...]:
    """List counts in order, preserving gaps through the last occupied bin."""
    return tuple(counts[i] for i in range(first, max(counts, default=first - 1) + 1))


################################################################
def main() -> None:
    """Print exact prime and fair-sign counts for each window and threshold."""
    widest = max(width for width, _ in WINDOWS)
    words = checked_words(X, widest)
    zeros: list[tuple[int, int]] = []
    for p, word in words.items():
        zeros.extend((p, i) for i, sign in enumerate(word, 1) if sign == "0")
    print(f"X={X} primes={len(words)} zeros_p_i={zeros}")
    for width, b in WINDOWS:
        exponent = width.bit_length() - 1
        h = exponent + b
        phase = Fraction(width, 2**exponent)
        intensity = Fraction(width, 2 ** (h + 1))
        sample = census(words, width, h)
        fair = fair_counts(width, h)
        if fair != gap_counts(width, h) or fair.total() != 2**width:
            raise ArithmeticError(f"Fair word counts disagree for J={width}, h={h}")
        excess: Counter[int] = Counter()
        starts: Counter[int] = Counter()
        for (i, r), count in sample.sites.items():
            excess[r] += count
            starts[i] += count
        print(
            f"J={width} b={b} h={h} u={phase} lambda={intensity}"
            f" clumps={sample.sites.total()} h_words={sample.overlapping_words}"
        )
        print(
            f"  primes_by_k={histogram(sample.frequencies)} fair_by_k={histogram(fair)}"
        )
        print(f"  by_r={histogram(excess)} by_i={histogram(starts, 1)}")
        if width == widest and excess:
            length = h + max(excess)
            locations: list[tuple[int, int]] = []
            for p, word in words.items():
                locations.extend((p, i) for i, _ in enumerate_sites(word, length))
            print(f"  longest={length} locations_p_i={locations}")


if __name__ == "__main__":
    main()
