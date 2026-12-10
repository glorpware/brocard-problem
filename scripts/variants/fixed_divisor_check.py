"""Finite-difference checks of the generalized dyadic fixed-divisor pattern."""

# --- Imports --- #
from __future__ import annotations

# --- Helpers --- #


################################################################
def expected(k: int) -> int:
    """Conjectural valuation for positive multiples of eight."""
    odd = k // (k & -k)
    return k // 2 - 3 * odd + odd.bit_count()


################################################################
def centered_root_mod(k: int, precision: int) -> list[int]:
    """Monic square-root polynomial in x=a(a+k-1), modulo 2^precision."""
    if k < 8 or k % 8 or precision < 1:
        raise ValueError("invalid length or precision")
    n = k // 4
    L = precision + n
    mask = (1 << L) - 1
    p = [1] + [0] * n
    for i in range(k // 2):
        c = i * (k - 1 - i)
        for j in range(n, 0, -1):
            p[j] = (p[j] + c * p[j - 1]) & mask
    q = [1]
    for j in range(1, n + 1):
        val = (p[j] - sum(q[i] * q[j - i] for i in range(1, j))) % (1 << (L - j + 1))
        if val % 2:
            raise ArithmeticError("nonintegral square-root coefficient")
        q.append(val // 2)
    return [v % (1 << precision) for v in reversed(q)]


################################################################
def evaluate(p: list[int], x: int, modulus: int) -> int:
    """Horner evaluation modulo a positive integer."""
    result = 0
    for c in reversed(p):
        result = (result * x + c) % modulus
    return result


################################################################
def check(k: int) -> bool:
    """Check every integer start using the first degree+1 evaluations."""
    e = expected(k)
    q = centered_root_mod(k, e + 1)
    return all(
        evaluate(q, a * (a + k - 1), 1 << (e + 1)) == 1 << e for a in range(k // 2 + 1)
    )


# --- Entry point --- #
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stop", type=int, default=1024)
    args = parser.parse_args()
    for k in range(8, args.stop + 1, 8):
        if not check(k):
            raise SystemExit(f"counterexample k={k}")
    print(f"Every multiple of eight from 8 through {args.stop // 8 * 8} passes.")
