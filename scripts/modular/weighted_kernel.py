"""B8.18: exact weighted omission certificate and independent kernel enumeration.

Run: python scripts/modular/weighted_kernel.py --through 2000
No floating-point weights, third-party packages, or silent enumeration truncation.
"""

import argparse
from math import factorial, isqrt, prod


def trial_primes(limit: int) -> list[int]:
    """List primes through the inclusive limit using trial division."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


def valuation(n: int, p: int) -> int:
    """Compute the exponent of p in n! by Legendre's formula."""
    e = 0
    while n:
        n //= p
        e += n
    return e


def jacobi(a: int, p: int) -> int:
    """Evaluate the Jacobi symbol by quadratic reciprocity."""
    a %= p
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if p % 8 in (3, 5):
                sign = -sign
        if a % 4 == p % 4 == 3:
            sign = -sign
        a, p = p % a, a
    return sign if p == 1 else 0


def reduce_rows(rows: list[int]) -> list[int]:
    """Return a reduced basis for the binary row space."""
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    for j in sorted(pivots):
        for k in pivots:
            if k > j and (pivots[k] >> j) & 1:
                pivots[k] ^= pivots[j]
    return list(pivots.values())


def packing(rows: list[int], reduced: list[int], weights: list[int]) -> int:
    """Product of minima of disjoint odd row-space supports."""
    odd = []
    for row in set(rows + reduced):
        if row.bit_count() % 2:
            minimum = min(w for j, w in enumerate(weights) if (row >> j) & 1)
            odd.append((minimum, row))
    used = 0
    bound = 1
    for minimum, row in sorted(odd, reverse=True):
        if not (used & row):
            used |= row
            bound *= minimum
    return bound


def method_a(n: int, primes: list[int]) -> tuple[bool, bool, bool]:
    """Legendre valuations, Jacobi reciprocity, row reduction, packing."""
    blocks = [(p, valuation(n, p) - (2 if p == 2 else 0)) for p in primes if p <= n]
    N = factorial(n) // 4
    assert prod(p**e for p, e in blocks) == N
    E = prod(p**e for p, e in blocks if e % 2 == 0)
    if E * E <= N:
        return False, False, False
    P = [p for p, e in blocks if p % 4 == 1 and e % 2 == 1]
    Q = [(p, p**e) for p, e in blocks if e % 4 == 2]
    D = prod(p**e for p, e in blocks if e % 4 == 0)
    weights = [w for _, w in Q]
    rows = [sum(1 << j for j, (q, _) in enumerate(Q) if jacobi(q, p) == -1) for p in P]
    reduced = reduce_rows(rows)
    rank_pass = len(reduced) < len(Q) or D * D > N
    bound = packing(rows, reduced, weights)
    return True, rank_pass, N * bound * bound < E * E


def increment_counts(n: int, counts: dict[int, int]) -> None:
    """Factor n independently of Legendre's formula; update exponents of n!."""
    d = 2
    while d * d <= n:
        while n % d == 0:
            counts[d] = counts.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        counts[n] = counts.get(n, 0) + 1


def max_product(columns: list[int], weights: list[int]) -> tuple[int, int]:
    """Column elimination tracks each zero relation, then enumerates their span."""
    pivots: dict[int, tuple[int, int]] = {}
    basis = []
    for j, value in enumerate(columns):
        mask = 1 << j
        while value:
            k = value.bit_length() - 1
            if k not in pivots:
                pivots[k] = (value, mask)
                break
            v, x = pivots[k]
            value ^= v
            mask ^= x
        if not value:
            basis.append(mask)
    if len(basis) > 20:
        raise ValueError("nullity exceeds enumeration cap; no result for this range")
    words = [0]
    for mask in basis:
        words += [mask ^ x for x in words]
    maximum = max(prod(w for j, w in enumerate(weights) if (x >> j) & 1) for x in words)
    return maximum, len(basis)


def method_b(counts: dict[int, int], N: int) -> tuple[bool, int]:
    """Incremental factorization, Euler's criterion, column relations, exact maximum."""
    blocks = {p: e - (2 if p == 2 else 0) for p, e in counts.items()}
    assert prod(p**e for p, e in blocks.items()) == N
    D = prod(p**e for p, e in blocks.items() if e % 4 == 0)
    Q = [p for p, e in blocks.items() if e % 4 == 2]
    weights = [q ** blocks[q] for q in Q]
    if (D * prod(weights)) ** 2 <= N:
        return False, 0
    P = [p for p, e in blocks.items() if p % 4 == 1 and e % 2 == 1]
    columns = [
        sum(1 << i for i, p in enumerate(P) if pow(q, (p - 1) // 2, p) == p - 1)
        for q in Q
    ]
    maximum, nullity = max_product(columns, weights)
    return (D * maximum) ** 2 > N, nullity


def scan(through: int) -> None:
    """Compare weighted omission certificates with exact kernel enumeration."""
    primes = trial_primes(through)
    counts: dict[int, int] = {}
    f = 1
    capacity, rank_only, packed, exact = [], [], [], []
    max_nullity = 0
    for n in range(2, through + 1):
        increment_counts(n, counts)
        f *= n
        if n < 4:
            continue
        cap, rank, pack = method_a(n, primes)
        survives, nullity = method_b(counts, f // 4)
        max_nullity = max(max_nullity, nullity)
        if survives and not pack:
            raise AssertionError(f"packing falsely excludes n={n}")
        if cap:
            capacity.append(n)
        if rank:
            rank_only.append(n)
        if pack:
            packed.append(n)
        if survives:
            exact.append(n)
    print("capacity survivors:", len(capacity))
    print("rank-only survivors:", len(rank_only))
    print("packing survivors:", packed)
    print("exact survivors:", exact)
    print("additional exclusions vs rank-only:", sorted(set(rank_only) - set(packed)))
    print("packing false positives:", sorted(set(packed) - set(exact)))
    print("max nullity among capacity survivors:", max_nullity)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=2000)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be at least 4")
    scan(args.through)
