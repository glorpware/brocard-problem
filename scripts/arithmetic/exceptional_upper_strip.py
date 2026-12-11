"""Finite exact checks for the exceptional lower-square norm restrictions.
Run: python3 exceptional_upper_strip.py --limit 2000
No factorial search, no independent proof review, no nonresidue cutoff claim.
"""

# --- Imports --- #
import argparse
import json
from math import isqrt, prod


# --- Arithmetic checks --- #
################################################################
def primes_trial(limit: int) -> list[int]:
    """List primes by trial division."""
    out: list[int] = []
    for n in range(2, limit + 1):
        if all(n % q for q in out if q <= isqrt(n)):
            out.append(n)
    return out


################################################################
def primes_sieve(limit: int) -> list[int]:
    """List primes using a byte sieve."""
    s = bytearray(b"\x01") * (limit + 1)
    s[:2] = b"\x00\x00"
    for q in range(2, isqrt(limit) + 1):
        if s[q]:
            s[q * q :: q] = b"\x00" * ((limit - q * q) // q + 1)
    return [i for i in range(2, limit + 1) if s[i]]


################################################################
def factor(n: int, ps: list[int]) -> list[tuple[int, int]]:
    """Factor n into prime and exponent pairs."""
    out: list[tuple[int, int]] = []
    for q in ps:
        if q * q > n:
            break
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        if e:
            out.append((q, e))
    if n > 1:
        out.append((n, 1))
    return out


################################################################
def leg(a: int, q: int) -> int:
    """Compute the Legendre symbol at q."""
    z = pow(a % q, (q - 1) // 2, q)
    return -1 if z == q - 1 else z


################################################################
def jacobi(a: int, n: int) -> int:
    """Reduce the Jacobi symbol by reciprocity."""
    a %= n
    j = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                j = -j
        a, n = n, a
        if a % 4 == n % 4 == 3:
            j = -j
        a %= n
    return j if n == 1 else 0


################################################################
def norm2(q: int) -> tuple[int, int]:
    """Find an integral representation in the norm form."""
    for b in range(isqrt(q) + 1):
        a = isqrt(q + 2 * b * b)
        if a * a == q + 2 * b * b:
            return a, b
    raise AssertionError(q)


################################################################
def check(limit: int) -> dict[str, object]:
    """Cross-check norm quotients and split-root conditions."""
    ps = primes_sieve(limit + 2)
    assert ps == primes_trial(limit + 2)
    squares = {q: {i * i % q for i in range(q)} for q in ps if q > 2}
    c = {
        "eligible_primes": 0,
        "norms": 0,
        "norm_witness_divisor_rows": 0,
        "split_roots": 0,
        "prime_quotients": 0,
        "paired_split_quotients": 0,
        "companion_pairs": 0,
        "companion_prime_pairs": 0,
        "norm2_fields": 0,
        "norm2_representations": 0,
        "global_survivors": 0,
    }
    examples: dict[str, list[object]] = {}
    for p in ps:
        if p > limit or p % 8 not in (5, 7):
            continue
        B, M = p + 2, p + 1
        d = p * B
        fac = factor(B, ps)
        assert prod(q**e for q, e in fac) == B
        if any(e != 1 or q % 8 not in (1, 7) for q, e in fac):
            continue
        c["eligible_primes"] += 1
        raw = [
            q
            for q in ps
            if q <= B
            and q > 2
            and (-p) % q not in squares[q]
            and (-B) % q not in squares[q]
        ]
        assert raw == [q for q in ps if 2 < q <= B and leg(-p, q) == leg(-B, q) == -1]
        if not raw:
            c["global_survivors"] += 1
            examples.setdefault("global_survivors", []).append(p)
        # Independent direct enumeration of divisibility by raw witnesses.
        marked: list[set[int]] = [set() for _ in range(p)]
        for q in raw:
            for r in range(q):
                if r * r % q == d % q:
                    for x in range(r, p, q):
                        marked[x].add(q)
        values = {}
        for x in range(1, p):
            V = (d - x * x) // (2 if x % 2 else 1)
            assert 0 < V < d
            assert V % 2
            assert V % p
            vf = factor(V, ps)
            assert prod(q**e for q, e in vf) == V
            assert jacobi(-p, V) == prod(leg(-p, q) ** e for q, e in vf) == -1
            neg = [(q, e) for q, e in vf if leg(-p, q) == -1]
            assert neg
            assert all(leg(-B, q) == -1 for q, e in neg)
            assert {q for q, e in neg if q <= B} == marked[x]
            c["norms"] += 1
            c["norm_witness_divisor_rows"] += len(neg)
            values[x] = V, neg
        # All roots at split primes; non-vacuous checks conditioned on
        # individual V having no raw-witness divisor <= B, not global H.
        seen: dict[int, tuple[int, int]] = {}
        for a in ps:
            if not 2 < a < p or d % a == 0 or d % a not in squares[a]:
                continue
            if leg(-p, a) != 1:
                continue
            hs = [h for h in range(1, a) if (h * (2 * M - h) - 1) % a == 0]
            assert len(hs) == 2
            assert hs[0] * hs[1] % a == 1
            Qs = []
            for h in hs:
                x = M - h
                V, neg = values[x]
                assert V % a == 0
                c["split_roots"] += 1
                if marked[x]:
                    continue
                Q = V // a
                assert h % 2 == 0
                assert B < Q < 2 * p
                assert factor(Q, ps) == [(Q, 1)]
                t = a - h
                G = 2 * M - Q
                assert a < G
                assert G * a > 2 * M * t
                assert Q not in seen or seen[Q] == (a, h)
                seen[Q] = (a, h)
                Qs.append(Q)
                c["prime_quotients"] += 1
            if len(Qs) == 2:
                n = min(Qs) - 1
                g = 2 * M - n
                assert g**3 > 8 * M * M
                assert g**3 > 54 * (n - M) ** 2
                c["paired_split_quotients"] += 1
                examples.setdefault("paired_split", [p, a, hs, Qs])
        # Every unordered proper factor pair, with both parities.
        for a in range(3, isqrt(B) + 1, 2):
            if B % a:
                continue
            b = B // a
            x1, x2 = B - a, B - 2 * a
            V1, V2 = values[x1][0], values[x2][0]
            Q1, Q2 = 2 * B - a - 2 * b, 2 * B - 2 * a - b
            assert a * Q1 == V1
            assert a * Q2 == V2
            c["companion_pairs"] += 1
            if not marked[x1] and not marked[x2]:
                assert B < min(Q1, Q2) <= max(Q1, Q2) < 2 * p
                assert factor(Q1, ps) == [(Q1, 1)]
                assert factor(Q2, ps) == [(Q2, 1)]
                n = min(Q1, Q2) - 1
                assert (2 * B - n) ** 2 > 9 * B
                c["companion_prime_pairs"] += 1
                examples.setdefault("companion_pair", [p, a, b, Q1, Q2])
        if p % 8 == 7:
            # Product of positive norms vs independent bounded search.
            A, Z = 1, 0
            for q in [p] + [q for q, e in fac]:
                a, b = norm2(q)
                A, Z = A * a + 2 * Z * b, A * b + Z * a
            while True:
                opts = [
                    (A, Z),
                    (3 * A + 4 * Z, 2 * A + 3 * Z),
                    (3 * A - 4 * Z, -2 * A + 3 * Z),
                ]
                a, b = min(opts, key=lambda ab: abs(ab[1]))
                if abs(b) >= abs(Z):
                    break
                A, Z = a, b
            assert d == A * A - 2 * Z * Z
            assert d >= 2 * Z * Z
            brute = []
            for z in range(1, isqrt(d // 2) + 1):
                a = isqrt(d + 2 * z * z)
                if a * a == d + 2 * z * z:
                    brute.append(z)
                    assert z % 2
                    assert z > 1
                    assert z < p
                    assert any(
                        q < p and d % q and d % q in squares[q]
                        for q, e in factor(z, ps)
                    )
            assert abs(Z) in brute
            c["norm2_fields"] += 1
            c["norm2_representations"] += len(brute)
    return {"limit": limit, "counts": c, "examples": examples}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=2000)
    args = parser.parse_args()
    print(json.dumps(check(args.limit), sort_keys=True, indent=2))
