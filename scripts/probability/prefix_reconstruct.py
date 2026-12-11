"""Reconstruct every coprime split with gap 1 modulo a full prime prefix.

M is the first prefix product with M**3 > N, P = N/M. Both tail
factors are units modulo M, and at least one is smaller than M.
The second implementation uses independently factored blocks, CRT
idempotents, and direct construction of the small complementary factor.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from hashlib import sha256
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# --- Helpers --- #


################################################################
def require(ok: bool, message: str) -> None:
    """Raise an error if the stated arithmetic check fails."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def sieve(n: int) -> list[int]:
    """List primes through n using the sieve of Eratosthenes."""
    a = bytearray(b"\1") * (n + 1)
    a[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p :: p] = b"\0" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if a[p]]


################################################################
def valuation(n: int, p: int) -> int:
    """Return the exponent of p in n!."""
    e = 0
    while n:
        n //= p
        e += n
    return e


################################################################
def block_list(n: int) -> list[tuple[int, int]]:
    """Return the full prime-power blocks of n!/4 using Legendre exponents."""
    return [(p, p ** (valuation(n, p) - 2 * (p == 2))) for p in sieve(n)]


################################################################
def trial_blocks(n: int) -> list[tuple[int, int]]:
    """Recover prime-power blocks independently by dividing n!/4."""
    rest = factorial(n) // 4
    out = []
    for p in range(2, n + 1):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            b = 1
            while rest % p == 0:
                rest //= p
                b *= p
            out.append((p, b))
    require(rest == 1, "incomplete trial factorization")
    return out


################################################################
def subsets(bs: list[int]) -> list[int]:
    """List every product obtained by selecting a subset of blocks."""
    out = [1]
    for b in bs:
        out += [b * x for x in out]
    return out


################################################################
def prefix(bs: list[tuple[int, int]], n_total: int) -> tuple[int, int]:
    """Find the first prefix whose cube exceeds the full product."""
    M = 1
    for k, (_, b) in enumerate(bs, 1):
        M *= b
        if n_total < M**3:
            return k, M
    raise ArithmeticError("no size-admissible prefix")


################################################################
def crt2(a: int, b: int, u: int, v: int) -> int:
    """Combine residues modulo the coprime moduli u and v."""
    # x=a mod u, x=b mod v; includes u=1 and v=1.
    if v == 1:
        return a % u
    return (a + u * ((b - a) * pow(u, -1, v) % v)) % (u * v)


################################################################
def reconstruct(n: int) -> tuple[int, int, set[int]]:
    """Reconstruct admissible splits by combining two prefix residues."""
    bs = block_list(n)
    N = prod(b for _, b in bs)
    k, M = prefix(bs, N)
    P = N // M
    H = isqrt(P)
    out: set[int] = set()
    require(H < M, "size threshold failed")
    for V in subsets([b for _, b in bs[:k]]):
        U = M // V
        # Tail V-factor W, and tail U-factor Z, each reconstructed by CRT.
        W = crt2(pow(V, -1, U) if U > 1 else 0, -U * P, U, V)
        Z = crt2(P * V, -pow(U, -1, V) if V > 1 else 0, U, V)
        require(W * Z % M == P % M, "complement residues disagree")
        for small, is_v in ((W, True), (Z, False)):
            if not 1 <= small <= H or P % small:
                continue
            other = P // small
            if gcd(small, other) != 1:
                continue
            v = V * (small if is_v else other)
            u = N // v
            require(
                u * v == N and gcd(u, v) == 1 and (v - u - 1) % M == 0,
                "invalid reconstructed split",
            )
            out.add(v)
    return bs[k - 1][0], k, out


################################################################
def independent(n: int) -> tuple[int, int, set[int]]:
    """Reconstruct the splits independently using prime-block idempotents."""
    N = factorial(n) // 4
    bs = trial_blocks(n)
    # Determine the prefix by division, not by the cube inequality.
    M = 1
    P = N
    k = 0
    for _, b in bs:
        k += 1
        P //= b
        M *= b
        if isqrt(P) < M:
            break
    else:
        raise ArithmeticError("no size-admissible prefix")
    qs = [b for _, b in bs[:k]]
    idempotents = [(M // q) * pow(M // q, -1, q) for q in qs]
    out: set[int] = set()
    for mask in range(1 << k):
        V = prod(q for j, q in enumerate(qs) if mask >> j & 1)
        U = M // V
        # CRT by individual blocks, direct inverse for the complementary residue.
        W = (
            sum(
                E * ((-U * P) % q if mask >> j & 1 else pow(V, -1, q))
                for j, (q, E) in enumerate(zip(qs, idempotents, strict=True))
            )
            % M
        )
        Z = P * pow(W, -1, M) % M
        for z, side in ((W, 1), (Z, 0)):
            if z == 0 or z * z > P:
                continue
            other, rem = divmod(P, z)
            if rem or gcd(z, other) > 1:
                continue
            v = V * (z if side else other)
            if (v - N // v - 1) % M != 0:
                raise ArithmeticError("independent CRT mismatch")
            out.add(v)
    return bs[k - 1][0], k, out


################################################################
def brute(n: int, pmax: int) -> set[int]:
    """Enumerate all unitary splits that satisfy the prefix congruence."""
    bs = trial_blocks(n)
    N = factorial(n) // 4
    M = prod(b for p, b in bs if p <= pmax)
    return {v for v in subsets([b for _, b in bs]) if (v - N // v - 1) % M == 0}


# --- Computation --- #


################################################################
def run(limit: int) -> dict[str, object]:
    """Compare both reconstructions and summarize the verified splits."""
    rows = []
    prefix_assignments = 0
    for n in range(4, limit + 1):
        a, b = reconstruct(n), independent(n)
        require(a == b, f"independent reconstruction mismatch at {n}")
        p, k, vals = a
        prefix_assignments += 1 << k
        if n <= 64:
            require(vals == brute(n, p), f"exhaustive mismatch at {n}")
        N = factorial(n) // 4
        nontrivial = sorted(vals - {1, N})
        rows.append(
            [
                n,
                p,
                k,
                len(vals),
                [str(v) for v in nontrivial],
                any(v - N // v == 1 for v in vals),
            ]
        )
        if n % 100 == 0:
            print(f"verified {n}", flush=True)
    digest = sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()
    return {
        "schema": "i4-prefix-reconstruction-v1",
        "range": [4, limit],
        "full_enumeration_through": min(64, limit),
        "rows_sha256": digest,
        "prefix_assignments": prefix_assignments,
        "nontrivial_rows": [r for r in rows if r[4]],
        "gap_one_indices": [r[0] for r in rows if r[5]],
        "selected_rows": [
            r
            for r in rows
            if r[0] in (4, 5, 6, 7, 8, 9, 16, 32, 64, 100, 200, 500, 1000, limit)
        ],
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the prefix reconstruction results for the requested range."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("limit must be at least 4")
    result = run(args.limit)
    args.output.write_text(
        json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
