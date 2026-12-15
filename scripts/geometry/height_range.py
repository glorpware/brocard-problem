"""Check the capped-exponent obstruction to H in every band above 2^53.

Run with python3 -I -B scripts/geometry/height_range.py. Both algorithms
use integer arithmetic. See docs/research/height-range.md for completeness.
"""

# --- Imports --- #
import argparse
from bisect import bisect_right
from collections.abc import Iterator
from dataclasses import dataclass
from math import gcd, isqrt, prod

# --- Configuration --- #
LOWER_BITS = 53
UPPER_BITS = 100
SCALE = 2**129 * 3**21


# --- Counting and bounds --- #
################################################################
@dataclass(frozen=True)
class Band:
    """Range of traces [lower, upper] and the maximum product of charges."""

    lower: int
    upper: int
    budget: int


################################################################
@dataclass(frozen=True)
class Count:
    """Count orientations with one small charge and retain cross-checks and hits."""

    cases: int
    sum_traces: int
    sum_charges: int
    survivors: int
    first: int | None


################################################################
def band(bits: int) -> Band:
    """Compute the integer floor of the seventh root in (16)."""
    upper = 2**bits
    cap = 0
    for j in range(4 * bits // 7, -1, -1):
        trial = cap + 2**j
        if SCALE * trial**7 <= upper**4:
            cap = trial
    # 3^21 in (16) contributes 3^3 to the seventh root.
    if not (27 * cap) ** 7 <= 2 ** (4 * bits - 129) < (27 * (cap + 1)) ** 7:
        raise ArithmeticError("incorrect integer root")
    return Band(upper // 2 + 1, upper, cap)


# --- First method, repeated primes and trial division --- #
################################################################
def sieve(limit: int) -> list[int]:
    """List the primes up to the inclusive limit by Eratosthenes."""
    keep = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if keep[p]:
            for j in range(p * p, limit + 1, p):
                keep[j] = 0
    return [p for p in range(2, limit + 1) if keep[p]]


################################################################
def powers(primes: list[int], index: int, start: int, upper: int) -> Iterator[int]:
    """Generate products with extra copies of each repeated prime allowed."""
    if index == len(primes):
        yield start
        return
    p = primes[index]
    x = start
    while x <= upper:
        yield from powers(primes, index + 1, x, upper)
        x *= p


################################################################
def small_neighbors(bounds: Band, primes: list[int]) -> Iterator[tuple[int, int]]:
    """Build d = x b with x powerful, b squarefree and gcd(x, b) = 1."""
    limit = isqrt(bounds.budget)
    squarefree = bytearray([1]) * (limit + 1)
    for p in primes:
        if p * p > limit:
            break
        for i in range(p * p, limit + 1, p * p):
            squarefree[i] = 0
    upper = bounds.upper + 2
    lower = bounds.lower - 2
    for r in range(1, isqrt(limit) + 1):
        if not squarefree[r]:
            continue
        small = primes[: bisect_right(primes, r)]
        repeated = [p for p in small if r % p == 0]
        max_b = limit // (r * r)
        for x in powers(repeated, 0, r * r, upper):
            first = (lower + x - 1) // x
            last = min(max_b, upper // x)
            for b in range(first, last + 1):
                if squarefree[b] and gcd(b, r) == 1:
                    yield x * b, r * r * b


################################################################
def trial_fits(n: int, budget: int, primes: list[int]) -> bool:
    """Test F(n) <= budget given all primes through the initial square root."""
    for p in primes:
        if p * p > budget:
            break
        if n % p:
            continue
        n //= p
        budget //= p
        if n % p == 0:
            budget //= p
            while n % p == 0:
                n //= p
    return n <= budget


################################################################
def trial_search(bounds: Band) -> Count:
    """Try both offsets from every small neighbor and test the opposite one."""
    primes = sieve(isqrt(bounds.budget))
    cases = total = charges = hits = 0
    earliest = None
    for d, f in small_neighbors(bounds, primes):
        for offset in (-2, 2):
            k = d + offset
            if bounds.lower <= k <= bounds.upper:
                cases += 1
                total += k
                charges += f
                if trial_fits(k + offset, bounds.budget // f, primes):
                    hits += 1
                    earliest = k if earliest is None else min(k, earliest)
    return Count(cases, total, charges, hits, earliest)


# --- Second method, fixed charge and a primorial gcd --- #
################################################################
def fixed_charge(f: int, upper: int) -> Iterator[int]:
    """Expand each cube-free value of F by increasing the exponents already at two."""
    repeated = []
    residual = f
    p = 2
    while p * p <= residual:
        if residual % p == 0:
            residual //= p
            if residual % p == 0:
                residual //= p
                if residual % p == 0:
                    return
                repeated.append(p)
        p += 1
    if f > upper:
        return
    stack = [(f, 0)]
    while stack:
        n, start = stack.pop()
        yield n
        # Nondecreasing indices choose a unique word for each product.
        for i in range(start, len(repeated)):
            m = n * repeated[i]
            if m <= upper:
                stack.append((m, i))


################################################################
def primorial_squares(budget: int) -> list[int]:
    """Build squared primorials through powers of two by independent primality tests."""
    squares = [1]
    primes: list[int] = []
    for level in range(1, (budget.bit_length() + 1) // 2 + 1):
        extra = []
        for n in range(2 ** (level - 1) + 1, 2**level + 1):
            # Restrict trial divisors to the needed prefix, even for primes.
            cutoff = bisect_right(primes, isqrt(n))
            if all(n % p for p in primes[:cutoff]):
                extra.append(n)
                primes.append(n)
        squares.append(squares[-1] * prod(extra) ** 2)
    return squares


################################################################
def gcd_fits(n: int, budget: int, square: int) -> bool:
    """Use the square of a primorial covering all primes through sqrt(budget)."""
    charged = gcd(n, square)
    if charged > budget:
        return False
    tail = n // charged
    overlap = gcd(tail, charged)
    while overlap > 1:
        tail //= overlap
        overlap = gcd(tail, charged)
    return charged * tail <= budget


################################################################
def gcd_search(bounds: Band) -> Count:
    """Enumerate by cost, then compare neighbors at distance four in either order."""
    squares = primorial_squares(bounds.budget)
    cases = total = charges = hits = 0
    earliest = None
    f = 1
    while f**2 <= bounds.budget:
        budget = bounds.budget // f
        # With h = ceil(bit_length / 2), 2^h exceeds sqrt(budget).
        square = squares[(budget.bit_length() + 1) // 2]
        for n in fixed_charge(f, bounds.upper + 2):
            if n < bounds.lower - 2:
                continue
            for m in (n - 4, n + 4):
                if 2 * bounds.lower <= n + m <= 2 * bounds.upper:
                    cases += 1
                    k = (n + m) // 2
                    total += k
                    charges += f
                    if gcd_fits(m, budget, square):
                        hits += 1
                        earliest = k if earliest is None else min(earliest, k)
        f += 1
    return Count(cases, total, charges, hits, earliest)


# --- Replay --- #
################################################################
def check(bits: int) -> Count:
    """Require both enumeration and opposite-neighbor tests to agree."""
    bounds = band(bits)
    first = trial_search(bounds)
    second = gcd_search(bounds)
    if first != second:
        raise ArithmeticError(f"disagreement for {bits=}: {first}, {second}")
    if first.survivors:
        raise ArithmeticError(f"inspect trace {first.first} at {bits=}")
    return first


################################################################
def main() -> None:
    """Verify all dyadic bands, failing on any discrepancy or surviving pair."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=UPPER_BITS)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    if not LOWER_BITS < args.through <= UPPER_BITS:
        parser.error(f"choose an endpoint from {LOWER_BITS + 1} to {UPPER_BITS}")
    total = 0
    for bits in range(LOWER_BITS + 1, args.through + 1):
        result = check(bits)
        total += result.cases
        if args.verbose:
            print(bits, band(bits).budget, result, flush=True)
    print(f"2^{LOWER_BITS} < k <= 2^{args.through}")
    print("Orientations tested per method", total)
    print("Survivors 0, with no divisibility filter on either neighbor")


if __name__ == "__main__":
    main()
