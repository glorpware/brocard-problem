#!/usr/bin/env python3
"""Combine necessary internal character rows with positive-only external rows.
All rows refer to d=sf((m+1)/2). Mode a uses Euler/bitsets; mode b
uses Jacobi/explicit coefficients and a different pivot order.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from math import isqrt

from positive_prime_sieve import (
    chi,
    jacobi,
    kernel_a,
    kernel_b,
    primes_to,
    symbol_a,
    symbol_b,
)

# --- Types --- #

Basis = dict[int, tuple[int, int, int]]
Row = tuple[str | int, int, int]
Masks = dict[str | int, int]


# --- Helpers --- #


################################################################
def insert(row: int, bit: int, proof: int, basis: Basis, high: bool) -> int:
    """Reduce a binary row while tracking the source rows of conflicts."""
    while row:
        k = row.bit_length() - 1 if high else (row & -row).bit_length() - 1
        if k not in basis:
            basis[k] = (row, bit, proof)
            return 0
        r, b, v = basis[k]
        row ^= r
        bit ^= b
        proof ^= v
    return proof if bit else 0


################################################################
def parity(x: int) -> int:
    """Return the parity of the number of set bits."""
    return x.bit_count() & 1


################################################################
def internal(
    n: int, ps: list[int], ds: list[int], mode: str, pre: Masks | None
) -> tuple[int, list[Row]]:
    """Build the support mask and internal character equations for n!."""
    ix = {p: i for i, p in enumerate(ps)}
    support = sum(1 << ix[p] for p in ds)
    odd = support & ~1
    rows: list[Row] = []
    for p in ps[1:]:
        if p > n:
            break
        i = ix[p]
        if mode == "a":
            assert pre is not None
            row = pre[p] & support
            c = parity(row) ^ int(p % 4 == 3)
            if support >> i & 1:
                rows.append((f"p={p}", row ^ (c << i), 0))
            elif c == 0:
                rows.append((f"p={p}", row, 0))
        else:
            vals = {q: int(jacobi(q, p) == -1) for q in ds if q != p}
            c = (sum(vals.values()) + int(p % 4 == 3)) % 2
            if p in ds:
                vals[p] = c
            elif c:
                continue
            rows.append((f"p={p}", sum(v << ix[q] for q, v in vals.items()), 0))
    # T=n!/4 is divisible by 8 for n>=8. Bits of odd units mod 8.
    if n >= 8:
        if mode == "a":
            assert pre is not None
            u = odd & pre["4"]
            v = odd & pre["8"]
        else:
            u = sum(1 << ix[p] for p in ds if p % 4 == 3)
            v = sum(1 << ix[p] for p in ds if p % 8 in (3, 5) and p != 2)
        c1, c2 = parity(u) ^ 1, parity(v)
        if support & 1:
            rows += [("2:4", u ^ c1, 0), ("2:8", v ^ c2, 0)]
        elif not (c1 or c2):
            rows += [("2:4", u, 0), ("2:8", v, 0)]
        else:
            rows.append(("2:span", (u if c2 else 0) ^ (v if c1 else 0), 0))
    return support, rows


################################################################
def make_pre(ps: list[int]) -> Masks:
    """Precompute character masks for odd primes and odd units modulo 8."""
    masks: Masks = {
        p: sum((chi(q, p) == -1) << i for i, q in enumerate(ps)) for p in ps[1:]
    }
    masks["4"] = sum((p % 4 == 3) << i for i, p in enumerate(ps) if p != 2)
    masks["8"] = sum((p % 8 in (3, 5)) << i for i, p in enumerate(ps) if p != 2)
    return masks


################################################################
def verify(
    proof: int, history: list[Row], dim: int, cap: int
) -> tuple[list[str | int], list[int]]:
    """Check a contradiction and return its labels and external primes."""
    subset = [z for j, z in enumerate(history) if proof >> j & 1]
    r, b = 0, 0
    for _, v, a in subset:
        r ^= v
        b ^= a
    assert r == 0
    assert b == 1
    assert len(subset) <= dim + 1
    ext = [key for key, _, _ in subset if isinstance(key, int)]
    assert 1 <= len(ext) <= cap + 1
    return [key for key, _, _ in subset], ext


################################################################
def scan(N: int, Q: int, mode: str) -> dict[str, object]:
    """Combine internal equations and external rows until a conflict."""
    qs = primes_to(Q)
    ps = [p for p in qs if p <= N]
    ix = {p: i for i, p in enumerate(ps)}
    pre = make_pre(ps) if mode == "a" else None
    test = chi if mode == "a" else jacobi
    label = symbol_a if mode == "a" else symbol_b
    high = mode == "a"
    F = 6
    output = []
    for n in range(4, N + 1):
        F *= n
        ds = (kernel_a if mode == "a" else kernel_b)(n, ps)
        support, history = internal(n, ps, ds, mode, pre)
        basis: Basis = {}
        for j, (_, r, b) in enumerate(history):
            assert r & ~support == 0
            assert not insert(r, b, 1 << j, basis, high)
        k = len(ds) - len(basis)
        first = negative = 0
        cert: list[str | int] = []
        ext: list[int] = []
        for q in qs:
            if q <= n:
                continue
            if mode == "a":
                f = F % q
            else:
                prod = 1
                for h in range(n + 1, q):
                    prod = prod * h % q
                f = -pow(prod, -1, q) % q
            a = test(f + 1, q)
            if a == -1 and not negative:
                negative = q
            if not first and a == 1 and test(-f, q) == 1:
                row = sum((test(p, q) == -1) << ix[p] for p in ds)
                b = int(label(f, q) == -1)
                j = len(history)
                history.append((q, row, b))
                proof = insert(row, b, 1 << j, basis, high)
                if proof:
                    first = q
                    cert, ext = verify(proof, history, len(ds), k)
            if first and negative:
                break
        m = isqrt(F + 1)
        square = m * m == F + 1
        if square:
            a = (m - 1) // 2
            d = sum(int((a + 1) % p == 0) << ix[p] for p in ds)
            assert all(parity(row & d) == b for _, row, b in history)
            assert negative == first == 0
        output.append(
            {
                "n": n,
                "r": len(ds),
                "k": k,
                "square": square,
                "negative": negative,
                "conflict": first,
                "certificate": cert,
                "external": ext,
            }
        )
    semantic = [
        {k: v for k, v in x.items() if k not in ("certificate", "external")}
        for x in output
    ]
    sha = hashlib.sha256(
        json.dumps(semantic, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    return {"N": N, "Q": Q, "mode": mode, "semantic_sha256": sha, "rows": output}


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the combined sieve results as JSON."""
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--N", type=int, default=1000)
    a.add_argument("--Q", type=int, default=10000)
    a.add_argument("--mode", choices=("a", "b"), default="a")
    args = a.parse_args()
    if not 4 <= args.N < args.Q:
        a.error("require 4<=N<Q")
    print(json.dumps(scan(args.N, args.Q, args.mode), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
