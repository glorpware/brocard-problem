"""Independent uncentered modular square-root coefficient check."""

# --- Imports --- #
from fixed_divisor_check import evaluate, expected

# --- Helpers --- #


################################################################
def check(k: int) -> bool:
    """Check the predicted valuation at all interpolation points for length k."""
    if k < 8 or k % 8:
        raise ValueError("positive multiple of eight required")
    m = k // 2
    e = expected(k)
    precision = e + 1
    p = [1] + [0] * m
    mask = (1 << (precision + m)) - 1
    # Original shifts a+i, not paired x=a(a+k-1).
    for i in reversed(range(k)):
        for j in range(m, 0, -1):
            p[j] = (p[j] + i * p[j - 1]) & mask
    q = [1]
    for j in range(1, m + 1):
        modulus = 1 << (precision + m - j + 1)
        n = (p[j] - sum(q[i] * q[j - i] for i in range(1, j))) % modulus
        if n % 2:
            raise ArithmeticError("nonintegral square-root coefficient")
        q.append(n // 2)
    return all(evaluate(q[::-1], a, 1 << precision) == 1 << e for a in range(m + 1))


# --- Entry point --- #
if __name__ == "__main__":
    for k in range(8, 513, 8):
        if not check(k):
            raise SystemExit(f"counterexample k={k}")
    print("Independent uncentered check: every multiple of 8 through 512 passes.")
