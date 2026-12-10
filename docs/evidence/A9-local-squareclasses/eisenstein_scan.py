"""Two bounded exact tests of Eisenstein status for factorial squarefree kernels.

Method A: sqrt(D) continued quotients, norm 4 before the first positive norm 1.
Method B: (1+sqrt(D))/2 continued quotients, parity of the norm-one denominator.
No large convergent coordinates are needed. See the accompanying proof.
"""

# --- Imports --- #
import argparse
import json
from math import isqrt

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def split_update(n: int, d: int) -> int:
    """Multiply the squarefree kernel by the squareclass of n."""
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            d = d // p if d % p == 0 else d * p
        p += 1
    if n > 1:
        d = d // n if d % n == 0 else d * n
    return d


################################################################
def split_legendre(n: int) -> int:
    """Compute the squarefree kernel of n! from its prime valuations."""
    d = 1
    for p in range(2, n + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        v, t = 0, n
        while t:
            t //= p
            v += t
        if v % 2:
            d *= p
    return d


################################################################
def integer_order(d: int, cap: int) -> tuple[bool | None, int]:
    """True means Eisenstein, False means an odd norm-four point exists."""
    if d in (5, 13):  # Explicit odd witnesses (3,1), (11,3).
        return False, 0
    a0 = isqrt(d)
    m, q, a = 0, 1, a0
    for i in range(cap):
        m = a * q - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        if i % 2:
            if q == 4:
                return False, i + 1
            if q == 1:
                return True, i + 1
    return None, cap


################################################################
def maximal_order(d: int, cap: int) -> tuple[bool | None, int]:
    """Track denominator parity in the different continued fraction."""
    s = isqrt(d)
    P, Q = 1, 2
    old, cur = 1, 0
    for i in range(cap):
        a = (P + s) // Q
        old, cur = cur, (a * cur + old) % 2
        newP = a * Q - P
        numerator = d - newP * newP
        assert numerator > 0
        assert numerator % Q == 0
        P, Q = newP, numerator // Q
        if i % 2 and Q == 2:
            return cur == 0, i + 1
    return None, cap


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the eisenstein scan calculations and report their results."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=68)
    parser.add_argument("--step-cap", type=int, default=2_000_000)
    args = parser.parse_args()
    rows = []
    d = 1
    for n in range(2, args.limit + 1):
        d = split_update(n, d)
        assert d == split_legendre(n)
        if d % 8 != 5:
            continue
        a, sa = integer_order(d, args.step_cap)
        b, sb = maximal_order(d, args.step_cap)
        if a is not None and b is not None:
            assert a == b, (n, d, a, b)
        rows.append(
            {
                "n": n,
                "D": d,
                "integer_order": a,
                "maximal_order": b,
                "integer_steps": sa,
                "maximal_steps": sb,
            }
        )
    print(
        json.dumps(
            {"range": [2, args.limit], "step_cap": args.step_cap, "rows": rows},
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
