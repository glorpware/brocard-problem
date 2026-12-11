"""Exact Bernoulli interpolation at 3, with CRT or direct character sums.
Run from the repository root with
python3 scripts/arithmetic/pell_padic/padic_scan.py /tmp/padic_moments 55
"""

# --- Imports --- #
import json
import subprocess
import sys
from fractions import Fraction
from math import comb, factorial, isqrt, lcm, prod

# --- Helpers --- #


################################################################
def require(c: object, msg: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not c:
        raise ValueError(msg)


################################################################
def prime_factors(n: int) -> list[int]:
    """Return the distinct prime divisors in increasing order."""
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


################################################################
def val(n: int, p: int) -> int:
    """Count the factors of p in the nonzero input."""
    require(n != 0, "valuation of zero")
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


################################################################
def kernel(n: int) -> int:
    """Compute the squarefree kernel of n!."""
    ps = [p for p in range(2, n + 1) if prime_factors(p) == [p]]
    return prod(p for p in ps if sum(val(j, p) for j in range(1, n + 1)) % 2)


################################################################
def disc(d: int) -> int:
    """Return the field discriminant for squarefree d."""
    return d if d % 4 == 1 else 4 * d


################################################################
def factors(delta: int) -> list[int]:
    """Split a fundamental discriminant into prime discriminants."""
    q = [p if p % 4 == 1 else -p for p in prime_factors(abs(delta)) if p != 2]
    q2 = delta // prod(q)
    require(q2 in (1, -4, 8, -8), "not fundamental")
    if q2 != 1:
        q.append(q2)
    return q


################################################################
def split(q: list[int]) -> tuple[list[int], list[int]]:
    """Balance the products of the two discriminant factor lists."""
    f = abs(prod(q))
    best: tuple[int, list[int]] = (1, [])
    for mask in range(1 << len(q)):
        A = abs(prod(q[i] for i in range(len(q)) if mask >> i & 1))
        if f >= A * A and best[0] < A:
            best = (A, [i for i in range(len(q)) if mask >> i & 1])
    a = [q[i] for i in best[1]]
    b = [v for i, v in enumerate(q) if i not in best[1]]
    return a, b


################################################################
def bernoulli(n: int) -> list[Fraction]:
    """Generate exact Bernoulli numbers from degree zero through n."""
    b = [Fraction(1)]
    for m in range(1, n + 1):
        b.append(-sum((comb(m + 1, j) * b[j] for j in range(m)), Fraction(0)) / (m + 1))
    return b


################################################################
def chi_prime(q: int, p: int) -> int:
    """Evaluate the quadratic character at the odd prime p."""
    if abs(q) % p == 0:
        return 0
    r = pow(q % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


################################################################
def interpolation(delta: int, p: int, t: int, m: int, exe: str, method: str) -> int:
    """Combine Bernoulli coefficients with modular character moments."""
    # p=3: odd m twists by omega=chi_-3; even m leaves chi unchanged.
    require(
        p % 2 == 1 and m % ((p - 1) // 2 * p ** (t - 1)) == 0,
        "bad interpolation degree",
    )
    d = delta if delta % 4 == 1 else delta // 4
    pstar = p if p % 4 == 1 else -p
    twisted = d * pstar // (p * p) if d % p == 0 else d * pstar
    q = delta if m % (p - 1) == 0 else disc(twisted)
    f = abs(q)
    # -B_m(psi)/m = -sum psi(a) [sum_j binom(m,j) B_j f^j a^(m-j)]/(m f).
    bs = bernoulli(m)
    co = [comb(m, m - i) * bs[m - i] * f ** (m - i) for i in range(m + 1)]
    den = lcm(*(x.denominator for x in co))
    # incorporate Euler factor before division (especially m=1, split mirror).
    euler = 1 - chi_prime(q, p) * p ** (m - 1)
    den *= m * f
    if euler == 0:
        return 0
    denv = val(den, p)
    M = p ** (t + denv)
    # original common polynomial denominator = den/(m*f).
    c = [int(-euler * x * (den // (m * f))) % M for x in co]
    a, b = split(factors(q))
    A, B = abs(prod(a)), abs(prod(b))
    inp = " ".join(map(str, [A, B, M, m, *c, len(a), len(b), *a, *b])) + "\n"
    command = [exe] + (["direct"] if method == "direct" else [])
    num = int(subprocess.check_output(command, input=inp, text=True))
    require(num % p**denv == 0, "nonintegral interpolation residue")
    divisor: int = p**denv
    modulus: int = p**t
    return (num // divisor) * pow(den // divisor, -1, modulus) % modulus


################################################################
def cap(n: int, D: int) -> tuple[int, int, int, int]:
    """Bracket the factorial height by consecutive Chebyshev values."""
    c = isqrt(D) + 1
    F = factorial(n) + 1
    k, a, b = 0, 1, c
    while b * b <= F:
        k, a, b = k + 1, b, 2 * c * b - a
    require(a * a <= F < b * b, "height bracket")
    return k, c, a, b


################################################################
def scan(exe: str, last: int) -> list[dict[str, object]]:
    """Compare odd and even interpolation degrees across the census."""
    rows = []
    cache = {}
    for n in range(4, last + 1):
        D = kernel(n)
        delta = disc(D)
        v = sum(val(j, 3) for j in range(1, n + 1)) // 2
        K, c, lo, hi = cap(n, D)
        if delta not in cache:
            residues: list[tuple[int, int]] = []
            for t in (1, 2, 3, 4):
                m = 3 ** (t - 1)
                r = interpolation(delta, 3, t, m, exe, "crt")
                other = interpolation(delta, 3, t, 2 * m, exe, "crt")
                require(r == other, f"odd/even disagree D={D} t={t}: {r}, {other}")
                if abs(disc(-D // 3 if D % 3 == 0 else -3 * D)) <= 10_000_000:
                    require(
                        r == interpolation(delta, 3, t, m, exe, "direct"),
                        "CRT/direct disagree",
                    )
                if residues:
                    require(
                        r % 3 ** (t - 1) == residues[-1][1], "precision inconsistency"
                    )
                residues.append((t, r))
                if r:
                    break
            cache[delta] = residues
        residues = cache[delta]
        t, r = residues[-1]
        ell = val(r, 3) if r else None
        loss = (ell + int(D % 3 != 0) + int(D % 8 == 5)) if ell is not None else None
        B = 3 ** max(0, v - loss) if loss is not None else None
        row = {
            "n": n,
            "D": D,
            "delta": delta,
            "v": v,
            "K": K,
            "c": c,
            "T_K": str(lo),
            "T_K1": str(hi),
            "residues": residues,
            "ell": ell,
            "loss": loss,
            "B": B,
            "excluded": B is not None and B > K,
        }
        rows.append(row)
        print(n, D, residues, ell, B, K, row["excluded"], file=sys.stderr, flush=True)
    return rows


if __name__ == "__main__":
    rows = scan(sys.argv[1], int(sys.argv[2]))
    print(json.dumps(rows, indent=2))
