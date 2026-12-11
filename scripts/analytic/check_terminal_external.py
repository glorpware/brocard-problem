#!/usr/bin/env python3
"""Exact author diagnostics for the terminal barrier and external recovery.
No external dependencies. Not a new Brocard search or independent review.
"""

# --- Imports --- #
import json
from collections import Counter
from collections.abc import Sequence
from math import factorial, gcd, isqrt, prod

# --- Types --- #
type Basis = dict[int, tuple[int, int]]


# --- Helpers --- #


################################################################
def primes(limit: int) -> list[int]:
    """List primes through the inclusive upper bound by sieving."""
    s = bytearray(b"\x01") * (limit + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if s[p]:
            s[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if s[p]]


PS = primes(20000)


################################################################
def valuation(n: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


################################################################
def blocks(n: int) -> dict[int, int]:
    """Return the prime exponents of n!/4."""
    E = {}
    for p in PS:
        if p > n:
            break
        k, e = n, 0
        while k:
            k //= p
            e += k
        E[p] = e - (2 if p == 2 else 0)
        assert E[p] > 0
    return E


################################################################
def leg(a: int, p: int) -> int:
    """Return the Legendre symbol of a modulo the odd prime p."""
    r = pow(a % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


################################################################
def bit(a: int, p: int) -> int:
    """Encode a nonzero Legendre symbol as a nonsquare indicator."""
    v = leg(a, p)
    assert v != 0
    return int(v == -1)


################################################################
def add_row(basis: Basis, mask: int, rhs: int = 0) -> bool:
    """Reduce an affine binary row in place and report a new pivot."""
    while mask:
        j = mask.bit_length() - 1
        if j not in basis:
            basis[j] = (mask, rhs)
            return True
        h, b = basis[j]
        mask, rhs = mask ^ h, rhs ^ b
    assert rhs == 0
    return False


################################################################
def rank(rows: list[int]) -> int:
    """Compute the binary rank of the supplied bit masks."""
    basis: Basis = {}
    for row in rows:
        add_row(basis, row)
    return len(basis)


################################################################
def matrix(
    E: dict[int, int], n: int, prefix: int
) -> tuple[list[int], int, list[int], list[int]]:
    """Build projected parity rows for the terminal and prefix primes."""
    odd_exponent_primes = [p for p in E if p != 2 and E[p] % 2]
    D = prod(p for p in E if E[p] % 2)
    tested = [p for p in E if p != 2 and (p * 2 > n or p <= prefix)]
    rows = [
        sum((int(q % 4 == 3)) << j for j, q in enumerate(odd_exponent_primes)),
        sum((int(q % 8 in (3, 5))) << j for j, q in enumerate(odd_exponent_primes)),
    ]
    for p in tested:
        row = sum(bit(q, p) << j for j, q in enumerate(odd_exponent_primes) if q != p)
        if p in odd_exponent_primes:
            row |= bit(-D // p, p) << odd_exponent_primes.index(p)
        elif bit(-D, p):
            continue  # Exactly one side is admissible; no projected row.
        rows.append(row)
    return odd_exponent_primes, D, tested, rows


################################################################
# For even exponents both allocations must be tried before rejecting a prime.
def direct_local(
    E: dict[int, int], D: int, C: int, tested: list[int]
) -> dict[int, bool] | None:
    """Find a compatible allocation by testing each local character."""
    if C % 8 != 1:
        return None
    A = D // C
    allocation = {2: False}  # False means the lower neighbour.
    for p in tested:
        if E[p] % 2:
            upper = C % p == 0
            if leg(-A if upper else C, p) != 1:
                return None
        else:
            if leg(C, p) == 1:
                upper = False
            elif leg(-A, p) == 1:
                upper = True
            else:
                return None
        allocation[p] = upper
    return allocation


################################################################
def lifted_root(t: int, p: int, k: int) -> int:
    """All odd-prime Hensel steps or four dyadic roots, no character calls."""
    mod = p
    roots = [r for r in range(p) if r * r % p == t % p]
    assert roots
    for _ in range(1, k):
        roots = [
            r + j * mod
            for r in roots
            for j in range(p)
            if (r + j * mod) ** 2 % (mod * p) == t % (mod * p)
        ]
        mod *= p
        assert roots
    return roots[0]


################################################################
def exact_local(E: dict[int, int], D: int, C: int, allocation: dict[int, bool]) -> None:
    """Verify each allocated valuation by constructing local roots."""
    A = D // C
    for p, upper in allocation.items():
        e = E[p]
        mod = p ** (e + 2)
        if upper:
            v = p ** ((e - int(C % p == 0)) // 2)
            u = lifted_root((C * v * v - 1) * pow(A, -1, mod) % mod, p, e + 2)
        else:
            u = p ** ((e - int(A % p == 0)) // 2)
            v = lifted_root((1 + A * u * u) * pow(C, -1, mod) % mod, p, e + 2)
        a, b = A * u * u, C * v * v
        assert (b - a - 1) % mod == 0
        assert valuation(a * b, p) == e


################################################################
# Every surviving bit mask needs its own independent prime-power lifts.
def terminal_checks() -> tuple[dict[str, int], list[list[int]]]:
    """Compare matrix nullities with exhaustive local allocations."""
    counts: Counter[str] = Counter()
    examples = []
    for n in range(8, 1001):
        E = blocks(n)
        for prefix in (0, n // 10):
            odd_exponent_primes, D, tested, rows = matrix(E, n, prefix)
            d = len(odd_exponent_primes) - rank(rows)
            assert d >= len(odd_exponent_primes) - len(tested) - 2
            counts["rank_cases"] += 1
            if n in (100, 250, 500, 1000):
                examples.append([n, prefix, len(odd_exponent_primes), len(tested), d])
            if n > 65:
                continue
            survivors = 0
            for x in range(1 << len(odd_exponent_primes)):
                C = prod(p for j, p in enumerate(odd_exponent_primes) if x >> j & 1)
                allowed = all((x & r).bit_count() % 2 == 0 for r in rows)
                allocation = direct_local(E, D, C, tested)
                assert allowed == (allocation is not None)
                counts["exhaustive_assignments"] += 1
                if allowed:
                    assert allocation is not None
                    survivors += 1
                    exact_local(E, D, C, allocation)
                    counts["exact_local_survivors"] += 1
                    counts["prime_power_lifts"] += len(allocation)
            assert survivors == 1 << d
    return dict(counts), examples


################################################################
def crt(a: int, m: int, b: int, n: int) -> int:
    """Combine two residues with coprime moduli into the least residue."""
    assert gcd(m, n) == 1
    return (a + m * ((b - a) * pow(m, -1, n) % n)) % (m * n)


################################################################
def recover(
    A: int, B: int, V: int, extra: Sequence[tuple[int, int]] = ()
) -> tuple[tuple[int, int] | None, bool]:
    """Choose the smaller cofactor from the larger fixed block product."""
    assert gcd(A, B) == gcd(A, V) == gcd(B, V) == 1
    m = A * B
    lower = A >= B
    r = crt(B * V, A, -pow(A, -1, B), B) if lower else crt(pow(B, -1, A), A, -A * V, B)
    for q, b in extra:
        value = (b - 1) * pow(A, -1, q) if lower else b * pow(B, -1, q)
        r = crt(r, m, value, q)
        m *= q
    if m * m <= V:
        return None, False
    if r <= 0 or r * r > V or V % r or gcd(r, V // r) != 1:
        return None, True
    a, b = (A * r, B * (V // r)) if lower else (A * (V // r), B * r)
    return ((a, b) if b - a == 1 else None), True


################################################################
def root_pair(F: int, q: int) -> list[int]:
    """List all square roots of F + 1 modulo q."""
    return [r for r in range(q) if (r * r - F - 1) % q == 0]


################################################################
# Keep the pivot rows and their prime witnesses together through CRT recovery.
def external(
    n: int, E: dict[int, int], accepting_only: bool
) -> tuple[str, tuple[int, int] | None, int, int, int]:
    """Recover a pair or a rejection using primes greater than n."""
    F = factorial(n)
    odd_exponent_primes = [p for p in E if E[p] % 2]
    D = prod(odd_exponent_primes)
    basis: Basis = {}
    chosen = []
    max_q = 0
    for q in PS:
        if q <= n or leg(-D, q) != 1:
            continue
        if accepting_only and leg(F + 1, q) == -1:
            continue
        row = sum(bit(p, q) << j for j, p in enumerate(odd_exponent_primes))
        if add_row(basis, row):
            chosen.append((q, row))
            max_q = q
        if len(basis) == len(odd_exponent_primes):
            break
    assert len(basis) == len(odd_exponent_primes)
    affine: Basis = {}
    for q, row in chosen:
        f = 1
        for i in range(2, n + 1):
            f = f * i % q
        assert f == F % q
        roots = root_pair(f, q)
        if not roots:
            assert not accepting_only
            return "nonresidue", None, max_q, 0, len(odd_exponent_primes)
        signs = {bit((r + 1) * pow(2, -1, q), q) for r in roots}
        assert len(signs) == 1
        add_row(affine, row, signs.pop())
    x = 0
    for j in sorted(affine):
        row, rhs = affine[j]
        x |= (rhs ^ ((x & row).bit_count() % 2)) << j
    assert all((x & row).bit_count() % 2 == rhs for row, rhs in affine.values())
    C = prod(p for j, p in enumerate(odd_exponent_primes) if x >> j & 1)
    A = prod(p ** E[p] for p in odd_exponent_primes if C % p)
    B = prod(p ** E[p] for p in odd_exponent_primes if C % p == 0)
    V = prod(p**e for p, e in E.items() if not e % 2)
    assert A * B * V == F // 4
    extra: list[tuple[int, int]] = []
    m = A * B
    if m * m <= V:
        for q in PS:
            if q <= n or leg(-D, q) != -1:
                continue
            if accepting_only and leg(F + 1, q) == -1:
                continue
            roots = root_pair(F, q)
            max_q = max(max_q, q)
            if not roots:
                return (
                    "supplement_nonresidue",
                    None,
                    max_q,
                    len(extra),
                    len(odd_exponent_primes),
                )
            bs = [(r + 1) * pow(2, -1, q) % q for r in roots]
            bs = [b for b in bs if leg(b, q) == leg(C, q)]
            assert len(bs) == 1
            extra.append((q, bs[0]))
            m *= q
            if m * m > V:
                break
    pair, complete = recover(A, B, V, extra)
    assert complete
    return (
        ("pair" if pair else "crt_rejection"),
        pair,
        max_q,
        len(extra),
        len(odd_exponent_primes),
    )


################################################################
def external_checks() -> tuple[dict[str, int], list[int], list[list[int | str]]]:
    """Compare both external modes with direct square tests."""
    counts: Counter[str] = Counter()
    max_q = [0, 0]
    cases: list[list[int | str]] = []
    for n in range(4, 301):
        E = blocks(n)
        F = factorial(n)
        m = isqrt(F + 1)
        actual = ((m - 1) // 2, (m + 1) // 2) if m * m == F + 1 else None
        for j in (0, 1):
            status, pair, q, extra, rows = external(n, E, bool(j))
            assert pair == actual
            counts[f"mode_{j}_{status}"] += 1
            counts[f"mode_{j}_basis_rows"] += rows
            counts[f"mode_{j}_supplement_primes"] += extra
            max_q[j] = max(max_q[j], q)
            if n in (4, 5, 6, 7, 8, 10, 12, 100, 300):
                cases.append([n, j, status, q, extra, rows])
    return dict(counts), max_q, cases


################################################################
def factor(n: int) -> dict[int, int]:
    """Factor a positive integer by trial division over the prime table."""
    E = {}
    for p in PS:
        if p * p > n:
            break
        if n % p == 0:
            e = valuation(n, p)
            E[p] = e
            n //= p**e
    if n > 1:
        E[n] = 1
    return E


################################################################
# Each coprime core needs a fresh exhaustive allocation of the square blocks.
def cofactor_checks() -> dict[str, int]:
    """Compare cofactor recovery with known pairs and exhaustive allocations."""
    counts: Counter[str] = Counter()
    for a in range(1, 5001):
        b = a + 1
        A = prod(p**e for p, e in factor(a).items() if e % 2)
        B = prod(p**e for p, e in factor(b).items() if e % 2)
        V = a * b // (A * B)
        assert a * b == A * B * V
        if A >= B:
            assert a // A <= b // B
        else:
            assert b // B <= a // A
        pair, complete = recover(A, B, V)
        if complete:
            assert pair == (a, b)
            counts["adjacent_recovered"] += 1
        else:
            counts["adjacent_need_supplement"] += 1
    for A in range(1, 26):
        for B in range(1, 26):
            if gcd(A, B) > 1:
                continue
            for mask in range(16):
                W = [p * p for j, p in enumerate((2, 3, 5, 7)) if mask >> j & 1]
                V = prod(W)
                if gcd(A * B, V) > 1 or (A * B) ** 2 <= V:
                    continue
                brute = []
                for x in range(1 << len(W)):
                    u = prod(w for j, w in enumerate(W) if x >> j & 1)
                    a, b = A * u, B * (V // u)
                    if b - a == 1:
                        brute.append((a, b))
                assert len(brute) <= 1
                pair, complete = recover(A, B, V)
                assert complete
                assert pair == (brute[0] if brute else None)
                counts["exhaustive_fixed_core_cases"] += 1
    return dict(counts)


# --- Entry point --- #
if __name__ == "__main__":
    t, rank_examples = terminal_checks()
    e, prime_maxima, external_examples = external_checks()
    print(
        json.dumps(
            {
                "terminal": t,
                "rank_examples_n_prefix_columns_tested_primes_nullity": rank_examples,
                "external": e,
                "prime_maxima_by_mode": prime_maxima,
                "external_examples_n_mode_status_q_supplements_rows": external_examples,
                "cofactor": cofactor_checks(),
                "scope": (
                    "Author diagnostics; modes 0 ordinary and 1 accepting-only. "
                    "No new search range."
                ),
            },
            sort_keys=True,
            indent=2,
        )
    )
