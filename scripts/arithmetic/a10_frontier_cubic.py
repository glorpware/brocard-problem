"""Bound the special-shift frontier using only nonzero cubic obstructions."""

# --- Imports --- #
import argparse
import hashlib
import json
from math import factorial, isqrt
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def prime_trial(cap: int) -> list[int]:
    """List primes from five through the cap using trial division."""
    return [
        p for p in range(5, cap + 1, 2) if all(p % q for q in range(2, isqrt(p) + 1))
    ]


################################################################
def prime_sieve(cap: int) -> list[int]:
    """List primes from five through the cap by sieving multiples."""
    a = bytearray(b"\x01") * (cap + 1)
    a[:2] = b"\x00\x00"
    for p in range(2, isqrt(cap) + 1):
        if a[p]:
            a[p * p :: p] = b"\x00" * ((cap - p * p) // p + 1)
    return [p for p in range(5, cap + 1) if a[p]]


################################################################
def jacobi(a: int, n: int) -> int:
    """Evaluate the Jacobi symbol for a positive odd denominator."""
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


# --- Computation --- #


################################################################
def scan(N: int, H: int, method: str) -> dict[int, list[int]]:
    """Find the least cubic obstruction prime for each sign and index."""
    cap = (N + H) // 3
    ps = prime_trial(cap) if method == "reflect" else prime_sieve(cap)
    best = {s: [0] * (N + 1) for s in (-1, 1)}
    for p in ps:
        if method == "reflect":
            signs = [e for e in (-1, 1) if pow(2 * e % p, (p - 1) // 2, p) == p - 1]
        else:
            signs = [e for e in (-1, 1) if jacobi(2 * e, p) == -1]
        if not signs:
            continue
        f = 1 if method == "reflect" else p - 1
        for t in range(1, min(H, p) + 1):
            n = 3 * p - t
            if 16 <= n <= N:
                for e in signs:
                    if method == "reflect":
                        # L=(f-e*(-1)^t)/f, so chi(L)=chi(f*(f-e*(-1)^t)).
                        k = f * (f - e * (-1 if t % 2 else 1)) % p
                        bad = pow(k, (p - 1) // 2, p) == p - 1
                    else:
                        # Descending factorial, no reflected expression.
                        bad = jacobi(1 - e * f, p) == -1
                    if bad and best[e][n] == 0:
                        best[e][n] = p
            if t < p:
                f = (f * t if method == "reflect" else f * pow(p - t, -1, p)) % p
    return best


################################################################
def edges(P: int) -> dict[str, object]:
    """Check obstruction depths at the four Wilson edge indices."""
    rows = []
    for p in prime_sieve(P):
        signs = [e for e in (-1, 1) if jacobi(2 * e, p) == -1]
        if not signs:
            continue
        mod = p * p
        w = 1
        for k in range(1, p):
            w = w * k % mod
        assert (w + 1) % p == 0
        wp = (w + 1) // p % p
        # Independently multiply n! modulo p^4 (no removed-block formula).
        target = {
            2 * p: (1, 2 * wp),
            2 * p + 1: (1, 2 * (wp - 1)),
            3 * p - 2: (1, 3 * (wp - 1)),
            3 * p - 1: (-1, 3 * wp),
        }
        m = p**4
        f = 1
        for n in range(1, 3 * p):
            f = f * n % m
            if n not in target:
                continue
            e, k = target[n]
            c = p * p + e
            h = (c * c - 1 - f) % m
            assert h % (p**3) == 0
            assert h // p**3 == (2 * e * k) % p
            if e not in signs:
                continue
            if k % p:
                depth: int | None = 4
            else:
                h = c * c - 1 - factorial(n)
                assert h
                v = 0
                while h % p == 0:
                    v += 1
                    h //= p
                depth = v + 1 if v % 2 or jacobi(2 * c * h, p) != 1 else None
            rows.append((p, n, e, wp, depth))
    # p=5 mod 8: at least one of the two reflected edge pairs has
    # its singular sign at depth four. The other sign fails at depth three.
    checked = [p for p in prime_sieve(P) if p % 8 == 5]
    for p in checked:
        edge = [row for row in rows if row[0] == p and row[1] >= 3 * p - 2]
        assert len(edge) == 2
        assert any(row[-1] == 4 for row in edge)
    return {
        "through_prime": P,
        "singular_rows": len(rows),
        "p_5_mod_8": len(checked),
        "exceptional_rows": [r for r in rows if r[-1] != 4],
        "row_sha256": hashlib.sha256(
            "".join(f"{r}\n" for r in rows).encode()
        ).hexdigest(),
    }


################################################################
def run(N: int, H: int, P: int) -> dict[str, object]:
    """Compare both scans and summarize witnesses by sign and distance."""
    a = scan(N, H, "reflect")
    b = scan(N, H, "direct")
    assert a == b
    digest = hashlib.sha256()
    bysign = {}
    for e, arr in a.items():
        found = [n for n in range(16, N + 1) if arr[n]]
        missing = [n for n in range(16, N + 1) if not arr[n]]
        for n in range(16, N + 1):
            digest.update(f"{e},{n},{arr[n]}\n".encode())
        record = max(found, key=lambda n: 3 * arr[n] - n)
        bysign[str(e)] = {
            "found": len(found),
            "missing": len(missing),
            "last_missing": missing[-20:],
            "max_t": [record, arr[record], 3 * arr[record] - record],
            "counts_t": {
                str(k): sum(3 * arr[n] - n <= k for n in found)
                for k in (3, 12, 24, 48, 96, 192, 384, H)
            },
        }
    return {
        "n": [16, N],
        "t_cap": H,
        "by_sign": bysign,
        "disagreements": 0,
        "both_found": sum(bool(a[-1][n] and a[1][n]) for n in range(16, N + 1)),
        "row_sha256": digest.hexdigest(),
        "wilson_edges": edges(P),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the cubic frontier certificate to the requested file."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=100000)
    parser.add_argument("--t-cap", type=int, default=512)
    parser.add_argument("--edge-prime", type=int, default=10000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.through, args.t_cap, args.edge_prime)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
