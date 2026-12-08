"""B8: residual square-cofactor CRT sieve, two independent finite methods.

Usage: python residual_crt.py --through 2000
No exact square-root test of N, floating-point arithmetic, or silent truncation.
"""

import argparse
from functools import cache
from math import gcd, isqrt, prod


def sieve(limit: int) -> list[int]:
    """Return the primes through the inclusive limit."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def exponent(n: int, p: int) -> int:
    """Compute the exponent of p in n! by Legendre's formula."""
    e = 0
    while n:
        n //= p
        e += n
    return e


@cache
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


@cache
def euler(a: int, p: int) -> int:
    """Compute the Legendre symbol of a unit modulo an odd prime."""
    v = pow(a % p, (p - 1) // 2, p)
    assert v in (1, p - 1)
    return 1 if v == 1 else -1


def kernel_rows(rows: list[int], width: int) -> list[int]:
    """Enumerate the binary kernel by elimination on bit-packed rows."""
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    basis = []
    for j in range(width):
        if j in pivots:
            continue
        x = 1 << j
        for k, row in sorted(pivots.items()):
            if (row & x).bit_count() % 2:
                x ^= 1 << k
        assert all((row & x).bit_count() % 2 == 0 for row in rows)
        basis.append(x)
    return span(basis)


def kernel_columns(columns: list[int]) -> list[int]:
    """Enumerate the binary kernel by tracking relations among columns."""
    pivots: dict[int, tuple[int, int]] = {}
    basis = []
    for j, v in enumerate(columns):
        x = 1 << j
        while v:
            k = v.bit_length() - 1
            if k not in pivots:
                pivots[k] = (v, x)
                break
            w, y = pivots[k]
            v ^= w
            x ^= y
        if not v:
            basis.append(x)
    return span(basis)


def span(basis: list[int]) -> list[int]:
    """Enumerate the binary linear combinations of the supplied basis."""
    if len(basis) > 20:
        raise ValueError("kernel nullity too large; no claim for this range")
    words = [0]
    for b in basis:
        words += [x ^ b for x in words]
    return words


def factor_next(n: int, counts: dict[int, int]) -> None:
    """Add the prime exponents of the next factorial factor to counts."""
    d = 2
    while d * d <= n:
        while n % d == 0:
            counts[d] = counts.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        counts[n] = counts.get(n, 0) + 1


def quotient_crt(congruences: list[tuple[int, int]]) -> tuple[int, int]:
    """Return r, F with 0 <= r < F and k == r (mod F)."""
    r, F = 0, 1
    for a, modulus in congruences:
        r += F * ((a - r) * pow(F, -1, modulus) % modulus)
        F *= modulus
    return r, F


def max_residue_products(blocks: list[int], modulus: int) -> dict[int, int]:
    """For each residue, keep the largest exact subset product."""
    values = {1 % modulus: 1}
    for block in blocks:
        updates = values.copy()
        for residue, value in values.items():
            target = residue * block % modulus
            updates[target] = max(updates.get(target, 0), value * block)
        values = updates
    return values


def mitm(blocks: list[int], r: int, F: int, low: int) -> bool:
    """Pair residues from disjoint halves; only their maximum products matter."""
    if len(blocks) > 40:
        raise ValueError("MITM cap; no claim for this range")
    middle = len(blocks) // 2
    left = max_residue_products(blocks[:middle], F)
    right = max_residue_products(blocks[middle:], F)
    for residue, value in left.items():
        target = r * pow(residue, -1, F) % F if F > 1 else 0
        if value * right.get(target, 0) >= low:
            return True
    return False


def method_a(n: int, primes: list[int], N: int) -> tuple[bool, bool, bool, int, int]:
    """Legendre valuations, Jacobi, row kernel, constructive CRT.

    Return capacity, kernel-budget, CRT survivors, viable words, F>=V words.
    Check the unique cofactor if F>=V; otherwise use modular meet-in-the-middle.
    """
    e = {p: exponent(n, p) - (2 if p == 2 else 0) for p in primes if p <= n}
    assert prod(p**v for p, v in e.items()) == N
    Q = [p for p, v in e.items() if v % 4 == 2]
    D = [p for p, v in e.items() if v % 4 == 0]
    V = prod(p ** (e[p] // 2) for p in D)
    if (V * prod(q ** (e[q] // 2) for q in Q)) ** 4 <= N:
        return False, False, False, 0, 0
    P = [p for p, v in e.items() if p % 4 == 1 and v % 2]
    rows = [sum(1 << j for j, q in enumerate(Q) if jacobi(q, p) == -1) for p in P]
    budget = crt = False
    words = unique = 0
    for word in kernel_rows(rows, len(Q)):
        selected = {q for j, q in enumerate(Q) if word >> j & 1}
        U = prod(q ** (e[q] // 2) for q in selected)
        if (U * V) ** 4 <= N:
            continue
        budget = True
        words += 1
        c = prod(selected)
        forced = [
            p
            for p, v in e.items()
            if p % 4 == 3 and (v % 2 or (p in Q and p not in selected))
        ]
        congruences = [
            (jacobi(c, p) * pow(U, -1, p ** e[p]) % p ** e[p], p ** e[p])
            for p in forced
        ]
        r, F = quotient_crt(congruences)
        if F >= V:
            unique += 1
        # t=U*k; k^4*U^4 > N. The smallest eligible integer k is
        # floor(floor(N/U^4)^(1/4))+1. No test of t^4-t^2=N.
        low = isqrt(isqrt(N // U**4)) + 1
        if F >= V:
            k = r if r else F
            # k is a unitary divisor of V iff it selects whole blocks.
            if low <= k <= V and V % k == 0 and gcd(k, V // k) == 1:
                crt = True
        elif mitm([p ** (e[p] // 2) for p in D], r, F, low):
            crt = True
    return True, budget, crt, words, unique


def method_b(counts: dict[int, int], N: int) -> tuple[bool, bool, bool]:
    """Incremental trial factorization, Euler characters, column kernel,
    enumerate D assignments and directly test prime-power congruences.
    """
    e = {p: v - (2 if p == 2 else 0) for p, v in counts.items()}
    assert prod(p**v for p, v in e.items()) == N
    Q = [p for p, v in e.items() if v % 4 == 2]
    D = [p for p, v in e.items() if v % 4 == 0]
    V = prod(p ** (e[p] // 2) for p in D)
    if (V * prod(q ** (e[q] // 2) for q in Q)) ** 4 <= N:
        return False, False, False
    P = [p for p, v in e.items() if p % 4 == 1 and v % 2]
    columns = [sum(1 << i for i, p in enumerate(P) if euler(q, p) == -1) for q in Q]
    budget = crt = False
    for word in kernel_columns(columns):
        selected = {q for j, q in enumerate(Q) if word >> j & 1}
        U = prod(q ** (e[q] // 2) for q in selected)
        if (U * V) ** 4 <= N:
            continue
        budget = True
        if len(D) > 20:
            raise ValueError("D enumeration cap; no claim for this range")
        # Compute s_p from individual Legendre symbols, not from c.
        forced = [
            (p**v, prod(euler(q, p) for q in selected))
            for p, v in e.items()
            if p % 4 == 3 and (v % 2 or (p in Q and p not in selected))
        ]
        products = [1]
        for p in D:
            block = p ** (e[p] // 2)
            products += [k * block for k in products]
        for k in products:
            t = U * k
            if t**4 > N and all((t - s) % m == 0 for m, s in forced):
                crt = True
    return True, budget, crt


def scan(through: int) -> None:
    """Compare both exact filters and report survivors at each stage."""
    primes = sieve(through)
    counts: dict[int, int] = {}
    f = 1
    capacity, budget, crt = [], [], []
    words = unique = 0
    for n in range(2, through + 1):
        factor_next(n, counts)
        f *= n
        if n < 4:
            continue
        N = f // 4
        a = method_a(n, primes, N)
        b = method_b(counts, N)
        assert a[:3] == b, (n, a, b)
        if a[0]:
            capacity.append(n)
        if a[1]:
            budget.append(n)
        if a[2]:
            crt.append(n)
        words += a[3]
        unique += a[4]
    print("capacity survivors:", len(capacity))
    print("exact kernel-budget survivors:", budget)
    print("CRT survivors:", crt)
    print("budget-viable kernel words:", words)
    print("words with F >= V:", unique)
    print("range:", 4, through, "inclusive; both methods agree per index")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=2000)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be >=4")
    scan(args.through)
