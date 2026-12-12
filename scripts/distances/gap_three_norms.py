"""Replay the even inert-valuation filter for Brown pairs at distance three.

The output counts starts passing an arithmetic condition. No factorial
square at those starts is asserted. Run without arguments for small controls,
or with --large for the disjoint window just beyond 10^15.
"""

# --- Imports --- #
import argparse
import json
from hashlib import sha256
from math import isqrt

# --- Two independent descriptions of an absolute norm --- #


################################################################
def valuation_mask(low: int, high: int) -> bytearray:
    """Remove integers with an odd valuation at a prime 3 or 5 modulo eight."""
    if not 1 <= low <= high:
        raise ValueError("expected a nonempty interval of positive integers")
    remaining = list(range(low, high + 1))
    good = bytearray([1]) * len(remaining)
    bound = isqrt(high)
    sieve = bytearray([1]) * (bound + 1)
    for prime in range(2, bound + 1):
        if not sieve[prime]:
            continue
        if prime * prime <= bound:
            span = (bound - prime * prime) // prime + 1
            sieve[prime * prime :: prime] = bytes(span)
        inert = prime % 8 in (3, 5)
        for i in range(-low % prime, len(remaining), prime):
            if not good[i]:
                continue
            value = remaining[i]
            odd = False
            while value % prime == 0:
                value //= prime
                odd = not odd
            remaining[i] = value
            if inert and odd:
                good[i] = 0

    # The unprocessed part of each survivor is 1 or a single prime.
    for i, value in enumerate(remaining):
        if value % 8 in (3, 5):
            good[i] = 0
    return good


################################################################
def norm_mask(low: int, high: int) -> bytearray:
    """Enumerate both signs of a²-2b² with 0 ≤ b ≤ √high and a nonnegative."""
    if not 1 <= low <= high:
        raise ValueError("expected a nonempty interval of positive integers")
    good = bytearray(high - low + 1)
    for b in range(isqrt(high) + 1):
        offset = 2 * b * b
        start = isqrt(offset + low - 1) + 1
        for a in range(start, isqrt(offset + high) + 1):
            good[a * a - offset - low] = 1
        if offset >= low:
            start = isqrt(offset - high - 1) + 1 if offset > high else 0
            for a in range(start, isqrt(offset - low) + 1):
                good[offset - a * a - low] = 1
    return good


# --- Consecutive triples and square controls --- #


################################################################
def window(first: int, count: int) -> dict[str, int | str | list[int]]:
    """Compare every term and start, including both ends of a closed window."""
    if first < 1 or count < 1:
        raise ValueError("first start and count must be positive")
    last = first + count - 1
    by_prime = valuation_mask(first + 1, last + 3)
    by_norm = norm_mask(first + 1, last + 3)
    if by_prime != by_norm:
        raise ArithmeticError("norm and prime masks disagree")

    starts = [
        first + index
        for index in range(count)
        if by_prime[index] and by_prime[index + 1] and by_prime[index + 2]
    ]
    via_norm: list[int] = []
    position = by_norm.find(b"\x01\x01\x01")
    while position != -1:
        via_norm.append(first + position)
        position = by_norm.find(b"\x01\x01\x01", position + 1)
    if starts != via_norm:
        raise ArithmeticError("triple positions disagree")

    # Exclude n..n+4 containing a square, independently from each end.
    residual = [n for n in starts if isqrt(n - 1) == isqrt(n + 4)]
    excluded = {
        root * root - shift
        for root in range(isqrt(first - 1) + 1, isqrt(last + 4) + 1)
        for shift in range(5)
    }
    if residual != [n for n in via_norm if n not in excluded]:
        raise ArithmeticError("square controls disagree")
    return {
        "first": first,
        "last": last,
        "individual_terms": sum(by_prime),
        "triples": len(starts),
        "after_square_filter": len(residual),
        "first_five_after_both": residual[:5],
        "mask_sha256": sha256(by_prime).hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print reproducible counts without saving a large dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--large", action="store_true", help="also check 10^15+1..+10^6"
    )
    args = parser.parse_args()
    checks = [window(1, 100_000), window(10**9 + 1, 100_000)]
    if args.large:
        checks.append(window(10**15 + 1, 1_000_000))
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
