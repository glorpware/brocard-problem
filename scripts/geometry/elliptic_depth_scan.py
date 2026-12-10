"""Check E6 initial depths by x-only ladder and Ward recurrence.

Run: python3 elliptic_depth_scan.py --bound 1000000
The candidate annihilator is verified by both methods, so the choice of
CM trace does not need to be certified. Only exceptional ranks are computed.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from functools import lru_cache
from math import isqrt

# --- Helpers --- #


################################################################
def primes(bound: int) -> list[int]:
    """List all primes through the inclusive bound."""
    if bound < 2:
        return []
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * ((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if sieve[p]]


################################################################
def split_representations(bound: int, prime_set: set[int]) -> dict[int, int]:
    """Record the odd coordinate of each split prime written as two squares."""
    result: dict[int, int] = {}
    for a in range(1, isqrt(bound) + 1, 2):
        for b in range(2, isqrt(bound - a * a) + 1, 2):
            p = a * a + b * b
            if p in prime_set:
                result[p] = a
    return result


################################################################
def candidates(p: int, odd: dict[int, int]) -> tuple[int, ...]:
    """Return candidate annihilators from the possible Frobenius traces."""
    if p % 4 == 3:
        return ((p + 1) // 4,)
    a = odd[p]
    return ((p + 1 - 2 * a) // 4, (p + 1 + 2 * a) // 4)


################################################################
def x_ladder(m: int, modulus: int, p: int) -> tuple[int, int]:
    """Return projective x-coordinates of mQ using differential addition."""

    ################################################################
    # x(kQ) = X/Z, x(Q)=25/4. Track adjacent multiples with difference Q.
    def double(t: tuple[int, int]) -> tuple[int, int]:
        """Double a point in projective x-coordinates."""
        x, z = t
        xx, zz = x * x % modulus, z * z % modulus
        return ((xx + 36 * zz) ** 2 % modulus, 4 * x * z * (xx - 36 * zz) % modulus)

    ################################################################
    def diffadd(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        """Add adjacent multiples of Q from their projective x-coordinates."""
        x, z = u
        y, w = v
        return (
            4 * (x * y + 36 * z * w) ** 2 % modulus,
            25 * (x * w - y * z) ** 2 % modulus,
        )

    left, right = (1, 0), (25, 4)
    for bit in bin(m)[2:]:
        middle = diffadd(left, right)
        if bit == "0":
            left, right = double(left), middle
        else:
            left, right = middle, double(right)
        if left[0] % p == left[1] % p == 0 or right[0] % p == right[1] % p == 0:
            raise ArithmeticError(f"nonprimitive ladder coordinate at {p}, {m}")
    return left


################################################################
def ward(m: int, modulus: int) -> int:
    """Evaluate the scaled division polynomial at Q via Ward's recurrence."""
    # W_j = 2^(j^2-1) psi_j(Q); -70 is invertible for p>=11.
    inverse = pow(-70, -1, modulus)
    base = (0, 1, -70, -1319901, 241717895860)

    ################################################################
    @lru_cache(None)
    def f(j: int) -> int:
        """Evaluate a term of the recurrence modulo the given modulus."""
        if j <= 4:
            return base[j] % modulus
        h = j // 2
        a, b, c, d = f(h - 1), f(h), f(h + 1), f(h + 2)
        if j % 2:
            return (d * b**3 - a * c**3) % modulus
        return b * (d * a * a - f(h - 2) * c * c) * inverse % modulus

    return f(m)


################################################################
def valuation(a: int, p: int) -> int:
    """Count the factors of p in a nonzero integer."""
    if a == 0:
        raise ValueError("zero has no finite valuation")
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


################################################################
def depth(p: int, odd: dict[int, int]) -> tuple[int, int]:
    """Find an annihilator and certify its initial p-adic depth."""
    # Four small primes use the exact denominator witnesses 2, 2639802, 140.
    if p in (2, 3, 5, 7):
        return 1, {2: 1, 3: 3, 5: 2, 7: 2}[p]
    for m in candidates(p, odd):
        if not 0 < m < p:
            raise ArithmeticError(f"invalid candidate {p}, {m}")
        x, z = x_ladder(m, p**3, p)
        w = ward(m, p**2)
        if (z % p == 0) != (w % p == 0):
            raise ArithmeticError(f"annihilator disagreement {p}, {m}")
        if w % p:
            continue
        t = 2
        while True:
            if (z == 0) != (w == 0):
                raise ArithmeticError(f"truncated valuation disagreement {p}, {m}, {t}")
            if w:
                v = valuation(w, p)
                if v < 1 or valuation(z, p) != 2 * v or x % p == 0:
                    raise ArithmeticError(f"exact valuation disagreement {p}, {m}")
                return v, m
            t += 1
            x, z = x_ladder(m, p ** (2 * t - 1), p)
            w = ward(m, p**t)
    raise ArithmeticError(f"no verified unit annihilator for {p}")


################################################################
def rank(p: int, m: int) -> int:
    """Strip factors from an annihilator until the exact order remains."""
    # Strip prime factors of m; both methods test each removal.
    q = 2
    residual = m
    factors: list[int] = []
    while q * q <= residual:
        if residual % q == 0:
            factors.append(q)
            while residual % q == 0:
                residual //= q
        q += 1
    if residual > 1:
        factors.append(residual)
    for q in factors:
        while m % q == 0:
            killed = x_ladder(m // q, p, p)[1] == 0
            if killed != (ward(m // q, p) == 0):
                raise ArithmeticError(f"rank disagreement {p}, {q}")
            if not killed:
                break
            m //= q
    return m


# --- Computation --- #


################################################################
def scan(bound: int) -> dict[str, object]:
    """Summarize verified prime depths and hash them in increasing prime order."""
    if bound < 0:
        raise ValueError("negative bound")
    ps = primes(bound)
    odd = split_representations(bound, set(ps))
    sha = hashlib.sha256()
    exceptions: list[list[int]] = []
    counts = {"all": len(ps), "split": 0, "inert": 0, "small_exact": 0}
    for p in ps:
        lam, m = depth(p, odd)
        counts["small_exact" if p < 11 else "split" if p % 4 == 1 else "inert"] += 1
        sha.update(f"{p},{lam}\n".encode("ascii"))
        if lam > 1:
            exceptions.append([p, rank(p, m), lam, m])
    return {
        "bound": bound,
        "counts": counts,
        "exceptions": exceptions,
        "columns": ["p", "rho_p", "lambda_p", "verified_annihilator"],
        "depth_sha256": sha.hexdigest(),
        "hash_encoding": "ASCII p,lambda followed by newline, increasing primes",
    }


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=1_000_000)
    args = parser.parse_args()
    print(json.dumps(scan(args.bound), indent=2))
