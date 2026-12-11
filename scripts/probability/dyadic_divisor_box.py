"""Exact dyadic divisor-box certificates, using only the standard library.

LLL discovers a basis. The verifier does not trust its reduction: it checks
membership and covolume, then enumerates the entire shifted enclosing ball
with rational arithmetic. Optional saved bases can be verified without LLL.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path

# --- Configuration --- #
INTERVALS = (
    (8, 8),
    (9, 9),
    (10, 10),
    (11, 11),
    (12, 12),
    (13, 13),
    (14, 14),
    (15, 15),
    (16, 17),
    (18, 19),
    (20, 24),
    (25, 25),
    (26, 28),
    (29, 30),
    (31, 31),
    (32, 50),
    (50, 70),
    (70, 100),
    (100, 130),
    (130, 150),
    (150, 180),
    (180, 200),
    (200, 220),
    (220, 240),
    (240, 260),
)


# --- Helpers --- #


################################################################
def require(ok: bool, message: str) -> None:
    """Raise an error if the stated arithmetic check fails."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def primes(n: int) -> list[int]:
    """List the odd primes up to n by trial division."""
    return [p for p in range(3, n + 1, 2) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def valuation(n: int, p: int) -> int:
    """Return the exponent of p in n!."""
    return (n - sum_digits(n, p)) // (p - 1)


################################################################
def sum_digits(n: int, p: int) -> int:
    """Sum the digits of n in base p."""
    s = 0
    while n:
        n, d = divmod(n, p)
        s += d
    return s


################################################################
def log5(p: int, e: int) -> int:
    """Lift the base-five logarithm of the sign-normalized residue modulo 2**e."""
    Q = 1 << e
    target = (p if p % 4 == 1 else -p) % Q
    a, r, power = target, 0, 5
    for j in range(e - 2):
        if a >> (j + 2) & 1:
            r += 1 << j
            a = a * pow(power, -1, Q) % Q
        power = power * power % Q
    require(
        a == 1 and pow(5, r, Q) == target and power == 1,
        "dyadic logarithm check failed",
    )
    return r


################################################################
def parameters(
    a: int, b: int
) -> tuple[int, list[int], list[int], list[int], list[int]]:
    """Build the dyadic depth and scaled exponent box for an interval."""
    e = valuation(a, 2) - 2
    require(e >= 3 and a <= b, "invalid interval")
    ps = primes(b)
    logs = [log5(p, e) for p in ps]
    caps = [valuation(b, p) for p in ps]
    C = max(caps)
    scales = [(C + c - 1) // c for c in caps]
    require(ps[0] == 3 and logs[0] % 2 == 1, "3 must supply an odd logarithm")
    return e, ps, logs, caps, scales


################################################################
def dot(a: list[int], b: list[int]) -> int:
    """Return the exact inner product of two coordinate vectors."""
    return sum(x * y for x, y in zip(a, b, strict=True))


################################################################
def gram_data(
    B: list[list[int]], target2: list[int]
) -> tuple[list[F], list[list[F]], list[F], int]:
    """Compute rational projection data and the determinant by exact elimination."""
    # Symmetric fraction-free elimination, including inner products with 2*center.
    d = len(B)
    G = [[dot(a, b) for b in B] + [dot(a, target2)] for a in B]
    G.append([dot(a, target2) for a in B] + [dot(target2, target2)])
    D, mu, t = [], [[F(0) for _ in B] for _ in B], []
    prev = 1
    for i in range(d):
        p = G[i][i]
        require(p > 0, "singular Gram matrix")
        D.append(F(p, prev))
        t.append(F(G[d][i], 2 * p))
        for j in range(i + 1, d):
            mu[j][i] = F(G[j][i], p)
        for j in range(i + 1, d + 1):
            for k in range(j, d + 1):
                value, rem = divmod(p * G[j][k] - G[j][i] * G[i][k], prev)
                require(rem == 0, "non-exact Gram elimination")
                G[j][k] = G[k][j] = value
        prev = p
    require(G[d][d] == 0, "center should lie in full span")
    return D, mu, t, prev


################################################################
def initial_basis(e: int, logs: list[int], scales: list[int]) -> list[list[int]]:
    """Construct a scaled basis for the dyadic logarithm kernel."""
    d, m = len(logs), 1 << (e - 2)
    inv = pow(logs[0], -1, m)
    return [[m * scales[0]] + [0] * (d - 1)] + [
        [((-v * inv + m // 2) % m - m // 2) * scales[0]]
        + [scales[j] * int(j == i) for j in range(1, d)]
        for i, v in enumerate(logs[1:], 1)
    ]


################################################################
def reduce_basis(B: list[list[int]], delta: F) -> list[list[int]]:
    """Reduce the basis by exact LLL and verify the resulting Gram data."""
    # Exact LLL row operations, with incremental Gram-Schmidt updates.
    d = len(B)
    B = [row[:] for row in B]
    D, mu, _, _ = gram_data(B, [0] * d)

    ################################################################
    def reduce(i: int, j: int) -> None:
        """Size-reduce a basis row against an earlier row."""
        r = (mu[i][j] + F(1, 2)).__floor__()
        if r:
            B[i] = [x - r * y for x, y in zip(B[i], B[j], strict=True)]
            for s in range(j):
                mu[i][s] -= r * mu[j][s]
            mu[i][j] -= r

    k = 1
    while k < d:
        reduce(k, k - 1)
        c = mu[k][k - 1]
        if D[k] >= (delta - c * c) * D[k - 1]:
            for j in range(k - 2, -1, -1):
                reduce(k, j)
            k += 1
            continue
        new = D[k] + c * c * D[k - 1]
        ratio = D[k - 1] / new
        D[k], D[k - 1] = D[k] * ratio, new
        B[k], B[k - 1] = B[k - 1], B[k]
        for j in range(k - 1):
            mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
        mu[k][k - 1] = c * ratio
        for i in range(k + 1, d):
            old = mu[i][k]
            mu[i][k] = mu[i][k - 1] - c * old
            mu[i][k - 1] = old + mu[k][k - 1] * mu[i][k]
        k = max(1, k - 1)
    # Recompute independently of the incremental state.
    dd, mm, _, _ = gram_data(B, [0] * d)
    require(dd == D and mm == mu, "LLL Gram state mismatch")
    require(
        all(abs(mu[i][j]) <= F(1, 2) for i in range(d) for j in range(i)),
        "size reduction failed",
    )
    require(
        all(D[i] >= (delta - mu[i][i - 1] ** 2) * D[i - 1] for i in range(1, d)),
        "Lovasz condition failed",
    )
    return B


################################################################
def verify_and_search(
    a: int, b: int, B: list[list[int]], cap: int
) -> dict[str, object]:
    """Verify the kernel lattice and enumerate its points in the exponent box."""
    e, ps, logs, caps, scales = parameters(a, b)
    d, m = len(ps), 1 << (e - 2)
    require(len(B) == d and all(len(row) == d for row in B), "bad basis shape")
    for row in B:
        require(
            all(x % w == 0 for x, w in zip(row, scales, strict=True)),
            "unscaled coordinate",
        )
        require(
            sum((x // w) * v for x, w, v in zip(row, scales, logs, strict=True)) % m
            == 0,
            "basis row outside lattice",
        )
    target2 = [w * c for w, c in zip(scales, caps, strict=True)]
    D, mu, t, det = gram_data(B, target2)
    require(det == (m * prod(scales)) ** 2, "incorrect lattice covolume")
    z, solutions = [0] * d, []
    nodes, leaves = 0, 0

    ################################################################
    def visit(i: int, R: F) -> None:
        """Enumerate the next coefficient within the remaining squared radius."""
        nonlocal nodes, leaves
        if i < 0:
            leaves += 1
            exponents = [
                sum(zj * row[k] for zj, row in zip(z, B, strict=True)) // scales[k]
                for k in range(d)
            ]
            if all(0 <= x <= c for x, c in zip(exponents, caps, strict=True)):
                value = prod(p**k for p, k in zip(ps, exponents, strict=True))
                require(value % (1 << e) in (1, (1 << e) - 1), "invalid solution")
                solutions.append(value)
            return
        c = t[i] - sum(z[j] * mu[j][i] for j in range(i + 1, d) if z[j])
        num, den = c.numerator, c.denominator
        r = R / D[i]
        require(r >= 0, "negative remaining radius")
        s = isqrt(r.numerator * den * den // r.denominator)
        for v in range(-((s - num) // den), (num + s) // den + 1):
            nodes += 1
            if nodes > cap:
                raise ArithmeticError("enumeration cap reached: no conclusion")
            z[i] = v
            visit(i - 1, R - (v - c) ** 2 * D[i])

    visit(d - 1, F(dot(target2, target2), 4))
    require(
        len(solutions) == len(set(solutions)) and 1 in solutions,
        "missing trivial solution",
    )
    if b <= 32:
        # Independent enumeration of all odd divisors by dividing the integer factorial.
        rem = factorial(b)
        while rem % 2 == 0:
            rem //= 2
        values = [1]
        for p in ps:
            powers = [1]
            while rem % p == 0:
                rem //= p
                powers.append(powers[-1] * p)
            values = [x * y for x in values for y in powers]
        require(rem == 1, "trial factorization incomplete")
        require(
            sorted(solutions)
            == sorted(v for v in values if v % (1 << e) in (1, (1 << e) - 1)),
            "direct divisor enumeration disagrees",
        )
    digest = sha256(json.dumps(B, separators=(",", ":")).encode()).hexdigest()
    return {
        "interval": [a, b],
        "depth": e,
        "dimension": d,
        "nodes": nodes,
        "ball_leaves": leaves,
        "solutions": [str(v) for v in sorted(solutions)],
        "basis_sha256": digest,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Generate or replay bases and write the interval certificates."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--intervals", nargs="+", help="a:b pairs; default archived intervals"
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--basis-input", type=Path)
    parser.add_argument("--basis-output", type=Path)
    parser.add_argument("--cap", type=int, default=1_000_000)
    args = parser.parse_args()
    intervals = (
        [tuple(map(int, x.split(":"))) for x in args.intervals]
        if args.intervals
        else INTERVALS
    )
    stored = json.loads(args.basis_input.read_text()) if args.basis_input else {}
    bases, rows = {}, []
    for a, b in intervals:
        key = f"{a}:{b}"
        if args.basis_input:
            B = stored[key]
        else:
            e, _, logs, _, scales = parameters(a, b)
            B = reduce_basis(
                initial_basis(e, logs, scales), F(99, 100) if a >= 200 else F(3, 4)
            )
        row = verify_and_search(a, b, B, args.cap)
        rows.append(row)
        bases[key] = B
        print(key, row["nodes"], row["solutions"], flush=True)
    if args.basis_output:
        args.basis_output.write_text(
            json.dumps(bases, separators=(",", ":")) + "\n", encoding="utf-8"
        )
    result = {"schema": "i4-dyadic-divisor-box-v1", "rows": rows}
    args.output.write_text(
        json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
