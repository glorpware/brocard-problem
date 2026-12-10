"""Exact complementary factorial block capacities for special shifts."""

# --- Imports --- #
import argparse
import hashlib
import json
from math import isqrt
from pathlib import Path
from typing import TypedDict

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Types --- #


################################################################
class MassRow(TypedDict):
    """Exclusion counts and unresolved indices for one signed shift."""

    u: int
    epsilon: int
    D: int
    excluded: int
    unresolved: int
    last_unresolved: int | None
    first_unresolved: list[int]


################################################################
class MassReport(TypedDict):
    """Summary of both factorial block tests over the scanned ranges."""

    n: list[int]
    u: list[int]
    pairs: int
    excluded: int
    disagreements: int
    rows: list[MassRow]
    row_sha256: str


# --- Helpers --- #


################################################################
def prime_sieve(n: int) -> list[int]:
    """List all primes through n using a sieve."""
    a = bytearray(b"\x01") * (n + 1)
    a[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if a[p]]


################################################################
def factorizations(n: int, method: str) -> list[list[tuple[int, int]]]:
    """Factor the integers through n into prime and exponent pairs."""
    if method == "sieve":
        f: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
        for p in prime_sieve(n):
            k = p
            while k <= n:
                for j in range(k, n + 1, k):
                    if f[j] and f[j][-1][0] == p:
                        f[j][-1] = (p, f[j][-1][1] + 1)
                    else:
                        f[j].append((p, 1))
                k *= p
        return f
    ps = [
        p for p in range(2, isqrt(n) + 1) if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    f = [[], []]
    for j in range(2, n + 1):
        a = []
        x = j
        for p in ps:
            if p * p > x:
                break
            k = 0
            while x % p == 0:
                x //= p
                k += 1
            if k:
                a.append((p, k))
        if x > 1:
            a.append((x, 1))
        f.append(a)
    return f


################################################################
def jacobi(a: int, n: int) -> int:
    """Evaluate the Jacobi symbol for a positive odd denominator."""
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        a, n = n, a
        if a % 4 == n % 4 == 3:
            s = -s
        a %= n
    return s if n == 1 else 0


################################################################
def budgets(D: int, ps: list[int], method: str) -> dict[int, int]:
    """Find the valuation limits at odd primes where D is a local nonsquare."""
    v = {}
    for p in ps:
        if p == 2:
            continue
        k = 0
        x = D
        while x % p == 0:
            x //= p
            k += 1
        symbol = (
            pow(x % p, (p - 1) // 2, p) == 1
            if method == "forced"
            else jacobi(x, p) == 1
        )
        if k % 2 or not symbol:
            v[p] = k
    return v


################################################################
def check(N: int, U: int) -> MassReport:
    """Compare forced and complementary block tests for each special shift."""
    ff = factorizations(N, "sieve")
    gg = factorizations(N, "trial")
    assert ff == gg
    ps = prime_sieve(N)
    roots = [(0, 0)] * (N + 1)
    F = 1
    for n in range(2, N + 1):
        F *= n
        if n >= 8:
            r = isqrt(F + 1)
            roots[n] = (r, r if r * r == F + 1 else r + 1)
    digest = hashlib.sha256()
    rows: list[MassRow] = []
    total = 0
    for u in range(1, U + 1):
        for e in (-1, 1):
            if u * u + e < 2:
                continue
            D = u * u + 2 * e
            v = budgets(D, ps, "forced")
            z = budgets(D, ps, "allowed")
            assert v == z
            ea = [0] * (N + 1)
            eb = [0] * (N + 1)
            A = 1
            B = 2
            unresolved = []
            for n in range(2, N + 1):
                # A uses forced blocks; the dyadic block of A is 2^(E-1).
                for p, k in ff[n]:
                    old = ea[p]
                    new = old + k
                    ea[p] = new
                    if p == 2:
                        A *= 2 ** (k if old else k - 1)
                    elif p in v and new > v[p]:
                        A *= p ** (k if old > v[p] else new)
                # B uses the complementary maximum permitted blocks.
                for p, k in gg[n]:
                    old = eb[p]
                    new = old + k
                    eb[p] = new
                    if p == 2:
                        continue
                    if p not in z or new <= z[p]:
                        B *= p**k
                    elif old <= z[p]:
                        B //= p**old
                if n < 8:
                    continue
                floor, ceil = roots[n]
                a = A - e > floor
                b = B + e < ceil
                assert a == b, (n, u, e)
                total += a
                if not a:
                    unresolved.append(n)
                digest.update(f"{u},{e},{n},{int(a)}\n".encode())
            rows.append(
                {
                    "u": u,
                    "epsilon": e,
                    "D": D,
                    "excluded": N - 7 - len(unresolved),
                    "unresolved": len(unresolved),
                    "last_unresolved": unresolved[-1] if unresolved else None,
                    "first_unresolved": unresolved[:8],
                }
            )
    return {
        "n": [8, N],
        "u": [1, U],
        "pairs": len(rows) * (N - 7),
        "excluded": total,
        "disagreements": 0,
        "rows": rows,
        "row_sha256": digest.hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the capacity report and print the last unresolved indices."""
    p = argparse.ArgumentParser()
    p.add_argument("--through", type=int, default=5000)
    p.add_argument("--u-through", type=int, default=32)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    r = check(a.through, a.u_through)
    a.output.write_text(json.dumps(r, sort_keys=True, indent=2) + "\n")
    print({k: v for k, v in r.items() if k != "rows"})
    print(
        "last unresolved",
        sorted(r["rows"], key=lambda x: x["last_unresolved"] or 0)[-5:],
    )


if __name__ == "__main__":
    main()
