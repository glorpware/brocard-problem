"""Two exact small-range scans for n! = a**q * (b**k-1).

The finite tuple scan requires a,b,q,k >=2. Pure powers at a=1 are
reported separately because q is then unrestricted. Standard library.
"""

# --- Imports --- #
import hashlib
import json
from itertools import product
from math import factorial, isqrt, prod

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def factor(f: int) -> list[tuple[int, int]]:
    """Factor the given positive integer by trial division."""
    out = []
    p = 2
    while p * p <= f:
        e = 0
        while f % p == 0:
            f //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if f > 1:
        out.append((f, 1))
    return out


################################################################
def legendre(n: int) -> list[tuple[int, int]]:
    """Find the prime exponents of n! by summing floor quotients."""
    out = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        e, j = 0, p
        while j <= n:
            e += n // j
            j *= p
        out.append((p, e))
    return out


################################################################
def binary(x: int, k: int) -> int:
    """Find the floor of the kth root by binary search."""
    lo, hi = 1, 1 << ((x.bit_length() + k - 1) // k)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**k <= x:
            lo = m
        else:
            hi = m
    return lo


################################################################
def newton(x: int, k: int) -> int:
    """Find the floor of the kth root by integer Newton iteration."""
    b = 1 << ((x.bit_length() + k - 1) // k)
    while True:
        c = ((k - 1) * b + x // b ** (k - 1)) // k
        if c >= b:
            return b
        b = c


################################################################
def powers_a(x: int) -> set[tuple[int, int]]:
    """Enumerate perfect-power representations by testing each exponent."""
    return {
        (b, k)
        for k in range(2, x.bit_length())
        if (b := binary(x, k)) >= 2 and b**k == x
    }


################################################################
def powers_b(x: int) -> set[tuple[int, int]]:
    """Recover perfect-power representations recursively from prime exponents."""
    out = set()
    for p in range(2, x.bit_length()):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        b = newton(x, p)
        if b >= 2 and b**p == x:
            out.add((b, p))
            out.update((c, p * k) for c, k in powers_b(b))
    return out


################################################################
def method_a(n: int) -> set[tuple[int, int, int, int, int]]:
    """Enumerate mixed-power rows by testing possible divisors."""
    f = factorial(n)
    factors = factor(f)
    out: set[tuple[int, int, int, int, int]] = set()
    for q in range(2, max(e for _, e in factors) + 1):
        for fs in product(*(range(e // q + 1) for _, e in factors)):
            a = prod(p**j for (p, _), j in zip(factors, fs, strict=True))
            if a > 1:
                out.update((n, a, q, b, k) for b, k in powers_a(f // a**q + 1))
    return out


################################################################
def method_b(n: int) -> set[tuple[int, int, int, int, int]]:
    """Enumerate residual factors using the exponent classes of n!."""
    factors = legendre(n)
    f = prod(p**e for p, e in factors)
    out: set[tuple[int, int, int, int, int]] = set()
    for q in range(2, max(e for _, e in factors) + 1):
        residuals = [1]
        for p, e in factors:
            residuals = [t * p**j for t in residuals for j in range(e % q, e + 1, q)]
        for t in residuals:
            if t == f:
                continue
            a = newton(f // t, q)
            assert a >= 2
            assert a**q * t == f
            out.update((n, a, q, b, k) for b, k in powers_b(t + 1))
    return out


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the mixed scan calculations and report their results."""
    rows: list[tuple[int, int, int, int, int]] = []
    pure: list[tuple[int, int, int]] = []
    hashes = [hashlib.sha256(), hashlib.sha256()]
    for n in range(4, 31):
        a, b = method_a(n), method_b(n)
        assert a == b, n
        for row in a:
            _, v, q, w, k = row
            assert v**q * (w**k - 1) == factorial(n)
        for h, result in zip(hashes, (a, b), strict=True):
            h.update(f"{n}:{sorted(result)}\n".encode())
        rows.extend(sorted(a))
        pa, pb = powers_a(factorial(n) + 1), powers_b(factorial(n) + 1)
        assert pa == pb
        pure.extend((n, base, k) for base, k in sorted(pa))
    print(
        json.dumps(
            {
                "range": [4, 30],
                "row_order": ["n", "a", "q", "b", "k"],
                "rows": rows,
                "pure_powers_row_order": ["n", "b", "k"],
                "pure_powers": pure,
                "count": len(rows),
                "sha256": [h.hexdigest() for h in hashes],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
