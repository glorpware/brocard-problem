"""Exact scaled-gap and fixed-divisor certificates for H3.

Compile h3_centered_words.cpp (method A) and h3_centered_bytes.cpp (method B)
with g++ -O3 -march=native -std=c++17 -fopenmp. Run with a fresh output path.
Both methods reconstruct their inputs; neither uses the other result file.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from fractions import Fraction
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path

# --- Configuration --- #
# All coefficient lists are in ascending order, except the square-root series.
F = Fraction


# --- Helpers --- #


################################################################
def mul(left: list[int], right: list[int]) -> list[int]:
    """Integer convolution."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


################################################################
def evaluate(poly: list[int], x: int, modulus: int | None = None) -> int:
    """Evaluate by Horner, optionally modulo an integer."""
    value = 0
    for coefficient in reversed(poly):
        value = value * x + coefficient
        if modulus is not None:
            value %= modulus
    return value


################################################################
def coefficients(k: int, method: str) -> tuple[int, list[int], list[int]]:
    """Construct the polynomial square-root part and its exact residual."""
    if k < 2 or k % 2:
        raise ValueError("positive even length required")
    m = k // 2
    p = [1]
    for i in range(k) if method == "A" else reversed(range(k)):
        p = mul(p, [i, 1])
    p[0] += 1
    if method == "A":
        q = [F(1)]
        for i in range(1, m + 1):
            q.append((p[-1 - i] - sum(q[j] * q[i - j] for j in range(1, i))) / F(2))
    else:
        # Independent construction: multiply the truncated binomial series
        # sqrt(1+i*T), rather than solving the coefficient recurrence of Q^2.
        q = [F(1)] + [F(0)] * m
        for i in reversed(range(k)):
            terms = [F(1)]
            for j in range(1, m + 1):
                terms.append(terms[-1] * F(3 - 2 * j, 2 * j) * i)
            q = [
                sum((q[r] * terms[j - r] for r in range(j + 1)), F(0))
                for j in range(m + 1)
            ]
    d = lcm(*(x.denominator for x in q))
    z = [int(x * d) for x in reversed(q)]
    b = [v - d * d * w for v, w in zip(mul(z, z), p, strict=True)]
    while b and b[-1] == 0:
        b.pop()
    if len(b) > m or z[-1] != d:
        raise ArithmeticError("invalid square-root approximation")
    return d, z, b


################################################################
def add(left: list[Fraction], right: list[Fraction], scale: Fraction) -> list[Fraction]:
    """Add a scaled rational polynomial, trimming trailing zeros."""
    result = left + [F(0)] * max(0, len(right) - len(left))
    for i, value in enumerate(right):
        result[i] += scale * value
    while result and result[-1] == 0:
        result.pop()
    return result


################################################################
def ceil(x: Fraction) -> int:
    """Exact rational ceiling."""
    return -(-x.numerator // x.denominator)


################################################################
def cbrt(n: int) -> int:
    """Least nonnegative integer whose cube is at least n."""
    if n < 0:
        raise ValueError("nonnegative radicand required")
    if n == 0:
        return 0
    a, b = 0, 1
    while b**3 < n:
        b *= 2
    while a + 1 < b:
        middle = (a + b) // 2
        if middle**3 >= n:
            b = middle
        else:
            a = middle
    return b


################################################################
def v2(n: int) -> int:
    """2-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError("positive integer required")
    return (n & -n).bit_length() - 1


################################################################
def prime(p: int) -> bool:
    """Trial division, sufficient for the small sieve moduli."""
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


################################################################
def denominator(k: int) -> int:
    """Minimal denominator predicted by the proved 2-adic formula."""
    if k < 2 or k % 2:
        raise ValueError("positive even length required")
    if k % 8 == 0:
        return 1
    return 1 << v2(factorial(k // 4 if k % 4 == 0 else k))


################################################################
def allowed(k: int, d: int, z: list[int], p: int, kind: str, method: str) -> set[int]:
    """Project all modular square solutions on start, gap, or scaled gap."""
    roots: list[list[int]] = [[] for _ in range(p)]
    for y in range(p) if method == "A" else reversed(range(p)):
        roots[y * y % p].append(y)
    fpoly = [1]
    if method == "B":
        for i in reversed(range(k)):
            fpoly = mul(fpoly, [i, 1])
        fpoly[0] += 1
    result: set[int] = set()
    for a in range(p) if method == "A" else reversed(range(p)):
        value = (
            (prod(range(a, a + k)) + 1) % p if method == "A" else evaluate(fpoly, a, p)
        )
        if not roots[value]:
            continue
        if kind == "start":
            result.add(a)
            continue
        za = (
            evaluate(z, a, p)
            if method == "A"
            else sum(c * pow(a, i, p) for i, c in enumerate(z)) % p
        )
        multiplier = 2 * a + k - 1 if kind == "tail" else 1
        result.update(multiplier * (za - d * y) % p for y in roots[value])
    return result


################################################################
def tables(
    k: int, d: int, z: list[int], first: int, stride: int, kind: str, method: str
) -> list[tuple[int, str]]:
    """Choose 96 deterministic restrictive tables; phase to the progression."""
    candidates = [8] + [p for p in range(k + 1, 2000) if prime(p)]
    rows: list[tuple[Fraction, int, str]] = []
    for p in candidates:
        residues = allowed(k, d, z, p, kind, method)
        flags = "".join(
            "1" if (first + stride * i) % p in residues else "0" for i in range(p)
        )
        if "0" in flags:
            rows.append((F(flags.count("1"), p), p, flags))
    rows.sort()
    return [(p, flags) for _, p, flags in rows[:96]]


################################################################
def domain(
    k: int,
    d: int,
    z: list[int],
    first: int,
    stride: int,
    count: int,
    kind: str,
    method: str,
    accelerator: Path,
) -> dict[str, object]:
    """Cover every offset in a finite arithmetic progression."""
    if not 0 <= count < 2**63 or first < 1 or stride < 1:
        raise ValueError("invalid or unsupported finite progression")
    ts = tables(k, d, z, first, stride, kind, method)
    transcript = "".join(f"{p} {flags}\n" for p, flags in sorted(ts))
    order = ts if method == "A" else ts[:12][::-1] + ts[12:][::-1]
    payload = f"{count} {len(order)}\n" + "".join(f"{p} {s}\n" for p, s in order)
    run = subprocess.run(
        [str(accelerator.resolve())],
        input=payload,
        text=True,
        capture_output=True,
        check=True,
    )
    offsets = [int(s) for s in run.stdout.splitlines()]
    if offsets != sorted(set(offsets)) or any(not 0 <= i < count for i in offsets):
        raise ArithmeticError("invalid accelerator output")
    expected = f"covered {count} positions, {len(offsets)} survivors"
    if run.stderr.strip() != expected:
        raise ArithmeticError("incomplete accelerator output")
    for i in offsets:
        if any(s[i % p] != "1" for p, s in ts):
            raise ArithmeticError("reported survivor fails a modular test")
    print(k, kind, method, expected, flush=True)
    return {
        "first": first,
        "stride": stride,
        "count": count,
        "survivors": [first + stride * i for i in offsets],
        "table_sha256": hashlib.sha256(transcript.encode()).hexdigest(),
        "primes": sorted(p for p, _ in ts),
    }


################################################################
def scaled_parameters(
    k: int, d: int, z: list[int], b: list[int]
) -> tuple[Fraction, int, int, int, int]:
    """Exact centered-gap parameters for k=2 mod 4, k>=6."""
    if k < 6 or k % 4 != 2 or not b or min(z) <= 0 or min(b) < 0:
        raise ValueError("scaled-gap sign or length hypotheses fail")
    t = [k - 1, 2]
    w = mul(t, z)
    g = mul(mul(t, t), b)
    L = F(g[-1], 2 * w[-1])
    u = add([F(c) for c in w], [L], F(-1))
    residual = add(add([F(c) for c in g], [F(c) for c in w], -2 * L), [L * L], F(1))
    if not residual or min(u) <= 0 or min(residual) <= 0 or len(residual) > len(u) - 2:
        raise ValueError("transformed coefficient hypotheses fail")
    K = max(ceil(value / u[i + 2]) for i, value in enumerate(residual))
    A = max(1, cbrt(ceil(F(K, 8))))
    stop = ceil(L + F(K, A * A))
    residues = allowed(k, d, z, 8, "tail", "A")
    if len(residues) != 1:
        raise ValueError("expected a unique dyadic scaled-gap class")
    first = L.numerator // L.denominator + 1
    first += (next(iter(residues)) - first) % 8
    return L, K, A, first, stop


################################################################
def quadratic_parameters(
    k: int, d: int, z: list[int], b: list[int]
) -> tuple[int, int, int, int, list[int]]:
    """Coefficient cutoff with a certified fixed-divisor gap progression."""
    if k < 8 or k % 4 or not b or min(z) <= 0 or min(b) < 0 or len(b) > len(z) - 2:
        raise ValueError("quadratic sign or degree hypotheses fail")
    C = max(ceil(F(v, 2 * z[i + 2])) for i, v in enumerate(b))
    if d == 1:
        divisor = gcd(*(evaluate(z, a) for a in range(k // 2 + 1)))
        M = 2 ** min(v2(divisor), v2(factorial(k)) - 1)
        residues = sorted({1 % M, -1 % M})
    else:
        M = 2
        residues = sorted(allowed(k, d, z, M, "gap", "A"))
    A = max(1, cbrt(ceil(F(C * len(residues), M))))
    J = ceil(F(C, A * A))
    if not 1 <= J < 2 * z[0] or J * A * A < C:
        raise ValueError("quadratic strict bracket hypotheses fail")
    return C, A, J, M, residues


# --- Computation --- #


################################################################
def classify(k: int, method: str, accelerator: Path) -> dict[str, object]:
    """Run the complete finite domains; a nonempty tail remains incomplete."""
    d, z, b = coefficients(k, method)
    if d != denominator(k):
        raise ArithmeticError("denominator formula mismatch")
    coefficient_hash = hashlib.sha256(
        json.dumps([d, z, b], separators=(",", ":")).encode()
    ).hexdigest()
    result: dict[str, object] = {"k": k, "D": d, "coefficient_sha256": coefficient_hash}
    intervals: list[tuple[int, int, int, str]] = []
    if k % 4 == 2:
        L, K, A, first, stop = scaled_parameters(k, d, z, b)
        intervals.append((first, 8, max(0, (stop - first + 7) // 8), "tail"))
        result.update(L=str(L), K=K, A=A, tail_stop=stop)
    else:
        C, A, J, M, residues = quadratic_parameters(k, d, z, b)
        for residue in residues:
            first = residue or M
            intervals.append((first, M, max(0, (J - first + M - 1) // M), "gap"))
        result.update(C=C, A=A, J=J, M=M, residues=residues)
    start = domain(k, d, z, 1, 1, A - 1, "start", method, accelerator)
    tails = [domain(k, d, z, *row, method, accelerator) for row in intervals]
    solutions: list[list[int]] = []
    starts = start["survivors"]
    if not isinstance(starts, list):
        raise TypeError("invalid survivor list")
    for a in starts:
        if not isinstance(a, int):
            raise TypeError("invalid start")
        value = prod(range(a, a + k)) + 1
        y = isqrt(value)
        if y * y == value:
            solutions.append([a, y])
    result.update(
        start=start,
        tails=tails,
        solutions=solutions,
        complete=all(not tail["survivors"] for tail in tails),
    )
    return result


# --- Entry point --- #


################################################################
def main() -> None:
    """Reproduce an exact certificate or a partial control result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["A", "B"], required=True)
    parser.add_argument("--accelerator", type=Path, required=True)
    parser.add_argument("--lengths", nargs="+", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    result = [classify(k, args.method, args.accelerator) for k in args.lengths]
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(result, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
