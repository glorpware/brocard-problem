"""Reproduce the two finite upper-half prime tests for V2.4 and the square checks."""

from bisect import bisect_right
from math import factorial, isqrt, prod

type Pair = tuple[int, int, int]
type Triple = tuple[int, int, int, int, int]
type Result = tuple[set[Pair], set[Triple]]

LIMIT = 800_000


def grouped(limit: int) -> Result:
    """Use a sieve, bounds for whole prime gaps and exact integer divisibility."""
    pairs: set[Pair] = set()
    triples: set[Triple] = set()
    flags = bytearray([1]) * limit
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes(len(flags[p * p :: p]))
    primes = [i for i, prime in enumerate(flags) if prime]
    left = 2
    for i, p in enumerate(primes):
        if left >= limit:
            break
        right = min(2 * p, limit)
        # On [left, right), p is the first prime above j/2.
        width = 2 * p - left - 1
        floor = p.bit_length() - 1
        count = bisect_right(primes, left) - i
        bound = (1 + (2 * p).bit_length() * width) // floor
        if count > bound:
            q = primes[i + bound]
            if count * floor >= 1 + (2 * q).bit_length() * (2 * q - left - 1):
                left = right
                continue
        # Use actual products for unresolved intervals, with exact size cutoffs.
        for j in range(left, right):
            band = primes[i : bisect_right(primes, j)]
            modulus = prod(band)
            f = 1
            for k in range(j + 1, 2 * p):
                f *= k
                for s in (-1, 1):
                    lower = f + s
                    if lower % modulus == 0:
                        pairs.add((j, k, s))
                        continue
                    witness = next(prime for prime in band if lower % prime)
                    if modulus.bit_length() > 2 + (2 * witness).bit_length() * (
                        2 * witness - 1 - j
                    ):
                        continue
                    total = f
                    for n in range(k + 1, 2 * witness):
                        total *= n
                        for t in (-1, 1):
                            if (total + t * lower) % modulus == 0:
                                triples.add((j, k, s, n, t))
        left = right
    if left < limit:
        raise ValueError("incomplete interval coverage")
    return pairs, triples


def individual(limit: int) -> Result:
    """Generate primes by trial division and use local residues for each j."""
    primes = [2]
    for x in range(3, limit, 2):
        for divisor in primes:
            if divisor * divisor > x:
                primes.append(x)
                break
            if x % divisor == 0:
                break
    pairs: set[Pair] = set()
    triples: set[Triple] = set()
    start = end = 0
    for j in range(2, limit):
        while 2 * primes[start] <= j:
            start += 1
        while end < len(primes) and primes[end] <= j:
            end += 1
        p = primes[start]
        # Above this threshold the band product exceeds 2*(2p)^(2p-1-j).
        # Thus a viable triple must have n >= 2p, forcing the pair test at p.
        too_large = (end - start) * (p.bit_length() - 1) >= 1 + (2 * p - 1 - j) * (
            2 * p
        ).bit_length()
        residue = 1
        for k in range(j + 1, 2 * p):
            residue = residue * k % p
            if too_large and residue not in (1, p - 1):
                continue
            for s in (1, -1):
                if too_large and (residue + s) % p:
                    continue
                for pos in range(start, end):
                    q = primes[pos]
                    lower = (prod(range(j + 1, k + 1)) + s) % q
                    if lower:
                        break
                else:
                    pairs.add((j, k, s))
                    continue
                # Verify potential triples locally, first at the failed prime q.
                current = (lower - s) % q
                for n in range(k + 1, 2 * q):
                    current = current * n % q
                    for t in (1, -1):
                        if (current + t * lower) % q:
                            continue
                        if all(
                            (
                                prod(range(j + 1, k + 1))
                                * (prod(range(k + 1, n + 1)) + t)
                                + t * s
                            )
                            % u
                            == 0
                            for u in primes[start:end]
                        ):
                            triples.add((j, k, s, n, t))
    return pairs, triples


def square_checks(found: Result) -> set[Triple]:
    """Check residual triples below the cutoffs proved in V2.6."""
    pairs, triples = found
    cutoffs = {
        4: 4,
        8: 6,
        144: 7,
        39_600: 22,
        363_600: 202,
        482_630_400: 38,
        6_223_392_000: 20,
    }
    candidates = triples.copy()
    for j, k, s in pairs:
        shift = factorial(k) + s * factorial(j)
        candidates.update(
            (j, k, s, n, t) for n in range(k + 1, cutoffs[shift]) for t in (-1, 1)
        )
    squares: set[Triple] = set()
    for j, k, s, n, t in candidates:
        value = factorial(n) + t * (factorial(k) + s * factorial(j))
        if isqrt(value) ** 2 == value:
            squares.add((j, k, s, n, t))
    return squares


def main() -> None:
    """Require both finite results to agree and print the exceptional tuples."""
    found = grouped(LIMIT)
    if individual(LIMIT) != found:
        raise ArithmeticError("the two upper-half tests disagree")
    print("Pairs (j,k,s)", sorted(found[0]))
    print("Triples (j,k,s,n,t) outside those pairs", sorted(found[1]))
    print("Sporadic squares (j,k,s,n,t)", sorted(square_checks(found)))


if __name__ == "__main__":
    main()
