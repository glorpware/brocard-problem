"""Give a modular nonsquare witness for every index in a specified interval.

Run python3 -I scripts/distances/wilson_frontier.py --blocks 1 2 ... 10
with actual block numbers. Block k has 10,000,000 indices and begins at
10^15 + (k-1)*10^7 + 1. Each JSON line is an independent completed block.
Replaying a list of missing blocks requires no previous state.
"""

# --- Imports --- #
import argparse
import json
from hashlib import sha256
from math import gcd, isqrt

# --- Configuration --- #
FIRST = 10**15 + 1
WIDTH = 10**7
PRIME_SPAN = 4096
MAX_PRIMES = 64

# --- Exact primality checks --- #


################################################################
def sieved_primes(last: int) -> list[int]:
    """Cross out composites in the next segment by their least prime divisor."""
    high = last + PRIME_SPAN
    bound = isqrt(high)
    prime = bytearray([1]) * (bound + 1)
    segment = bytearray([1]) * PRIME_SPAN
    for p in range(2, bound + 1):
        if not prime[p]:
            continue
        if p * p <= bound:
            prime[p * p :: p] = bytes((bound - p * p) // p + 1)
        first = max(p * p, last + 1 + (-(last + 1)) % p)
        if first <= high:
            segment[first - last - 1 :: p] = bytes((high - first) // p + 1)
    return [last + i for i, bit in enumerate(segment, start=1) if bit][:MAX_PRIMES]


################################################################
def lucas_witness(p: int) -> int:
    """Return a base of order p-1 modulo every prime divisor or fail closed."""
    if p < 3 or p % 2 == 0:
        raise ValueError("expected an odd candidate above two")
    cofactor = p - 1
    divisor = 2
    factors: list[int] = []
    while divisor * divisor <= cofactor:
        if cofactor % divisor == 0:
            factors.append(divisor)
            while cofactor % divisor == 0:
                cofactor //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if cofactor > 1:
        factors.append(cofactor)
    for base in range(2, min(2048, p)):
        if pow(base, p - 1, p) == 1 and all(
            gcd(pow(base, (p - 1) // q, p) - 1, p) == 1 for q in factors
        ):
            return base
    raise ArithmeticError(f"unproved prime {p}")


# --- Two directions and two tests of the quadratic character --- #


################################################################
def descending(first: int, last: int, primes: list[int]) -> bytearray:
    """Reflect by Wilson, clear a square denominator, then use Euler's test."""
    positions = bytearray(last - first + 1)
    pending = len(positions)
    for ordinal, p in enumerate(primes, start=1):
        d = p - last - 1
        tail = 1
        for term in range(2, d + 1):
            tail = tail * term % p
        exponent = (p - 1) // 2
        for i in range(len(positions) - 1, -1, -1):
            if not positions[i]:
                # (d!)²(n! + 1) = d!(d! + (-1)^(d+1)) modulo p.
                cleared = tail * (tail + (1 if d & 1 else -1)) % p
                if pow(cleared, exponent, p) == p - 1:
                    positions[i] = ordinal
                    pending -= 1
                    if not pending:
                        return positions
            d += 1
            tail = tail * d % p
    raise ArithmeticError(f"{pending} indices lack an Euler witness")


################################################################
def jacobi(a: int, odd: int) -> int:
    """Compute a Jacobi symbol by supplements at two and reciprocity."""
    if odd < 1 or not odd & 1:
        raise ValueError("expected a positive odd denominator")
    a %= odd
    sign = 1
    while a:
        shift = (a & -a).bit_length() - 1
        if shift & 1 and odd & 7 in (3, 5):
            sign = -sign
        a >>= shift
        if a & odd & 2:
            sign = -sign
        a, odd = odd % a, a
    return sign if odd == 1 else 0


################################################################
def ascending(first: int, last: int, primes: list[int]) -> bytearray:
    """Recover the initial factorial by its complement and multiply forward."""
    positions = bytearray(last - first + 1)
    for ordinal, p in enumerate(primes, start=1):
        lucas_witness(p)
        complement = 1
        for j in range(first + 1, p):
            complement = complement * j % p
        residue = (-pow(complement, -1, p)) % p
        for i in range(len(positions)):
            if positions[i] == 0 and jacobi(residue + 1, p) == -1:
                positions[i] = ordinal
            residue = residue * (first + i + 1) % p
        if 0 not in positions:
            return positions
    raise ArithmeticError("not all indices have a Jacobi witness")


# --- Replay and entry point --- #


################################################################
def verify(first: int, last: int) -> dict[str, int | str | list[int]]:
    """Compare every first witness and report the byte-stream checksum."""
    if first < 1 or last < first:
        raise ValueError("expected a nonempty positive interval")
    primes = sieved_primes(last)
    if not primes or primes[0] <= max(2, last) or primes != sorted(set(primes)):
        raise ArithmeticError("invalid test primes")
    a = descending(first, last, primes)
    b = ascending(first, last, primes)
    if len(a) != last - first + 1 or a != b or 0 in a or max(a) > len(primes):
        raise ArithmeticError("witness tables are incomplete or disagree")
    used = max(a)
    return {
        "first": first,
        "last": last,
        "tested": len(a),
        "prime_offsets": [p - last for p in primes[:used]],
        "counts": [a.count(i) for i in range(1, used + 1)],
        "last_round_example": first + a.index(used),
        "sha256": sha256(a).hexdigest(),
    }


################################################################
def main() -> None:
    """Emit a line only when every position in that block has been verified."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--blocks", nargs="+", required=True, choices=range(1, 11), type=int
    )
    args = parser.parse_args()
    blocks: list[int] = args.blocks
    if len(blocks) != len(set(blocks)):
        parser.error("duplicate block")
    for block in blocks:
        first = FIRST + (block - 1) * WIDTH
        print(json.dumps(verify(first, first + WIDTH - 1)), flush=True)


if __name__ == "__main__":
    main()
