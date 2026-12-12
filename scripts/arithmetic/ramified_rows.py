"""Compare the odd-valuation character rows with all odd rows on n!/4."""

# --- Imports --- #
from dataclasses import dataclass
from functools import cache
from math import gcd, isqrt, prod

# --- Configuration --- #
FIRST = 4
LAST = 2048
KNOWN = {4: (2, 3), 5: (5, 6), 7: (35, 36)}


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Spaces:
    """Upper squarefree parts under two choices of quadratic constraints."""

    kernel: int
    ramified: frozenset[int]
    extended: frozenset[int]


# --- Helpers --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Reject a discrepancy even when running under optimization."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def squarefree(k: int) -> int:
    """Remove squares by repeated division on small inputs."""
    ensure(k > 0, "positive input required")
    for d in range(2, isqrt(k) + 1):
        while k % (d * d) == 0:
            k //= d * d
    return k


################################################################
def prime_list(n: int) -> tuple[int, ...]:
    """Make a sieve through n, including both endpoints."""
    sieve = [True] * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for multiple in range(p * p, n + 1, p):
                sieve[multiple] = False
    return tuple(p for p in range(2, n + 1) if sieve[p])


################################################################
def odd_power(n: int, p: int) -> bool:
    """Compute factorial exponent parity from Legendre's floors."""
    parity = 0
    while n:
        n //= p
        parity ^= n & 1
    return parity != 0


################################################################
@cache
def residues(p: int) -> frozenset[int]:
    """List nonzero squares by their positive representatives."""
    return frozenset(x * x % p for x in range(1, (p + 1) // 2))


################################################################
def row_kernel(rows: list[int], columns: tuple[int, ...]) -> frozenset[int]:
    """Eliminate rows, then solve the pivot bits from smallest to largest."""
    echelon: dict[int, int] = {}
    for value in rows:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in echelon:
                echelon[pivot] = value
                break
            value ^= echelon[pivot]
    words = [0]
    for j in range(len(columns)):
        if j in echelon:
            words = [x | (((x & echelon[j]).bit_count() & 1) << j) for x in words]
        else:
            words += [x | (1 << j) for x in words]
    return frozenset(
        prod(p for j, p in enumerate(columns) if word & (1 << j)) for word in words
    )


################################################################
def by_rows(n: int, primes: tuple[int, ...]) -> Spaces:
    """Build the row masks from actual quadratic residues and cofactors."""
    columns = tuple(p for p in primes if odd_power(n, p))
    d = prod(columns)
    required: list[int] = []
    extra: list[int] = []
    for p in primes[1:]:
        squares = residues(p)
        ramified = d % p == 0
        if not ramified and -d % p not in squares:
            continue
        row = 0
        for j, q in enumerate(columns):
            factor = -(d // q) if q == p else q
            if factor % p not in squares:
                row |= 1 << j
        (required if ramified else extra).append(row)
    return Spaces(
        d, row_kernel(required, columns), row_kernel(required + extra, columns)
    )


################################################################
def column_relations(pairs: list[tuple[int, int]]) -> set[int]:
    """Form squarefree products by reducing column syndromes from low bits."""
    basis: dict[int, tuple[int, int]] = {}
    words = {1}
    for p, mask in pairs:
        k = p
        while mask:
            bit = mask & -mask
            if bit not in basis:
                basis[bit] = (k, mask)
                break
            factor, syndrome = basis[bit]
            mask ^= syndrome
            k = k * factor // gcd(k, factor) ** 2
        if mask == 0:
            words |= {w * k // gcd(w, k) ** 2 for w in words}
    return words


################################################################
@cache
def nonsquare(x: int, p: int) -> bool:
    """Use Euler's criterion, never treating a zero as a unit."""
    ensure(x % p != 0, "symbol on a nonunit")
    return pow(x, (p - 1) // 2, p) == p - 1


################################################################
def compatible(k: int, d: int, p: int) -> bool:
    """Direct disjunction with the two signs at any unramified odd prime."""
    return not nonsquare(k, p) or not nonsquare(-(d // k), p)


################################################################
def by_columns(d: int, primes: tuple[int, ...]) -> Spaces:
    """Build syndromes independently and test representability at other primes."""
    active = [p for p in primes if d % p == 0]
    odd = [p for p in active if p != 2]
    masks = {
        q: sum(1 << i for i, p in enumerate(odd) if q != p and nonsquare(q, p))
        for q in active
    }
    total = sum(1 << i for i, p in enumerate(odd) if p % 4 == 3)
    for mask in masks.values():
        total ^= mask
    for i, p in enumerate(odd):
        masks[p] |= total & (1 << i)
    words = column_relations(list(masks.items()))
    outside = [p for p in primes if p != 2 and d % p]
    passed = {k for k in words if all(compatible(k, d, p) for p in outside)}
    return Spaces(d, frozenset(words), frozenset(passed))


################################################################
def check_index(n: int, d: int, primes: tuple[int, ...]) -> Spaces:
    """Check both constructions, the identity, and known square classes."""
    spaces = by_rows(n, primes)
    ensure(spaces == by_columns(d, primes), f"row and column mismatch at {n}")
    ensure(1 in spaces.extended <= spaces.ramified, "invalid containment")
    if n in KNOWN:
        a, b = KNOWN[n]
        ensure(squarefree(b) in spaces.extended, "known Brown root")
        ensure(squarefree(a) * squarefree(b) == d, "known factorization")
    return spaces


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the different nullities and the extra primes needed to reduce them."""
    primes = prime_list(LAST)
    d = 1
    nontrivial = [0, 0]
    maxima = [0, 0]
    last = [0, 0]
    totals = [0, 0]
    exceptions: list[int] = []
    all_indices = 0
    nonzero_cases = 0
    for n in range(2, LAST + 1):
        u = squarefree(n)
        d = d * u // gcd(d, u) ** 2
        if n < FIRST:
            continue
        all_indices += 1
        spaces = check_index(n, d, tuple(p for p in primes if p <= n))
        if d % 4 != 3:
            nonzero_cases += 1
            if len(spaces.ramified) == 1:
                exceptions.append(n)
        for i, words in enumerate((spaces.ramified, spaces.extended)):
            totals[i] += len(words) - 1
            maxima[i] = max(maxima[i], len(words).bit_length() - 1)
            if len(words) > 1:
                nontrivial[i] += 1
                last[i] = n
    print("indices, D not 3 mod 4, exceptions", all_indices, nonzero_cases, exceptions)
    print("ramified rows and all odd rows")
    print("nontrivial indices, last, maximal nullity, nonidentity words")
    for row in zip(nontrivial, last, maxima, totals, strict=True):
        print(*row)


if __name__ == "__main__":
    main()
