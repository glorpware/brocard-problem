"""Exact split-prime certificate census; no analytic or factorial search.
Usage: python3 exceptional_split_closeout.py --limit 1000000 --cap 1000
"""

# --- Imports --- #
import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import isqrt, prod


# --- Arithmetic checks --- #
################################################################
def spf_table(n: int) -> list[int]:
    """Build a smallest-prime-factor table."""
    s = list(range(n + 1))
    for q in range(2, isqrt(n) + 1):
        if s[q] == q:
            for k in range(q * q, n + 1, q):
                if s[k] == k:
                    s[k] = q
    return s


################################################################
def sieve(n: int) -> list[int]:
    """Sieve all primes through n."""
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for q in range(2, isqrt(n) + 1):
        if s[q]:
            s[q * q : n + 1 : q] = b"\x00" * ((n - q * q) // q + 1)
    return [q for q in range(2, n + 1) if s[q]]


################################################################
def spf_factor(n: int, s: list[int]) -> list[int]:
    """Factor using the smallest prime divisor table."""
    fs = []
    while n > 1:
        q = s[n]
        fs.append(q)
        n //= q
    return fs


################################################################
def trial_factor(n: int, primes: list[int]) -> list[int]:
    """Factor by trial division over the supplied primes."""
    fs = []
    for q in primes:
        if q * q > n:
            break
        while n % q == 0:
            fs.append(q)
            n //= q
    if n > 1:
        fs.append(n)
    return fs


################################################################
def admissible(fs: list[int]) -> bool:
    """Check squarefreeness and the companion residue classes."""
    return len(set(fs)) == len(fs) and all(q % 8 in (1, 7) for q in fs)


################################################################
def residual(p: int, fs: list[int]) -> bool:
    """Recognize the remaining semiprime pattern."""
    if p % 8 != 5 or len(fs) != 2:
        return False
    a, b = sorted(fs, key=lambda q: q % 8, reverse=True)
    return a % 8 == 7 and b % 8 == 1 and pow(a, (b - 1) // 2, b) == b - 1


################################################################
def method_a(
    limit: int, cap: int
) -> list[tuple[int, tuple[int, ...], int, int, str, int, str]]:
    """Test split certificates with Euler symbols."""
    s = spf_table(max(limit + 2, cap))
    ps = [q for q in range(2, len(s)) if s[q] == q]
    small = [q for q in ps if 3 <= q <= cap]
    out = []
    for p in ps:
        if not 17 <= p <= limit or p % 8 not in (5, 7):
            continue
        B, M = p + 2, p + 1
        fs = spf_factor(B, s)
        if not admissible(fs):
            continue
        first, certificate, kind = 0, 0, "none"
        first_kind = "none"
        for q in small:
            if q >= p:
                break
            if pow(p * B % q, (q - 1) // 2, q) != 1:
                continue
            first = first or q
            hs = [h for h in range(1, q) if (h * (2 * M - h) - 1) % q == 0]
            assert len(hs) == 2
            assert hs[0] * hs[1] % q == 1
            assert min(hs) >= 2
            if pow(-p % q, (q - 1) // 2, q) == q - 1:
                tag = "raw"
            elif any(h % 2 for h in hs):
                tag = "odd"
            elif any((2 * M * h - h * h - 1) // q <= B for h in hs):
                tag = "size"
            else:
                tag = "none"
            if q == first:
                first_kind = tag
            if tag != "none":
                certificate, kind = q, tag
                break
        out.append(
            (p, tuple(fs), int(residual(p, fs)), first, first_kind, certificate, kind)
        )
    return out


################################################################
def method_b(
    limit: int, cap: int
) -> list[tuple[int, tuple[int, ...], int, int, str, int, str]]:
    """Cross-check by enumerating square residues."""
    ps = sieve(max(limit + 2, cap))
    small = [q for q in ps if 3 <= q <= cap]
    trial = [q for q in ps if q * q <= limit + 2]
    roots: dict[int, dict[int, list[int]]] = {q: {} for q in small}
    for q in small:
        for x in range(1, q):
            roots[q].setdefault(x * x % q, []).append(x)
    out = []
    for p in ps:
        if not 17 <= p <= limit or p % 8 not in (5, 7):
            continue
        B, M, d = p + 2, p + 1, p * (p + 2)
        fs = trial_factor(B, trial)
        assert prod(fs) == B
        if len(set(fs)) != len(fs) or any(q % 8 not in (1, 7) for q in fs):
            continue
        rs = False
        if p % 8 == 5 and len(fs) == 2:
            a, b = sorted(fs, key=lambda q: q % 8, reverse=True)
            rs = a % 8 == 7 and b % 8 == 1 and all(x * x % b != a % b for x in range(b))
        first, certificate, kind = 0, 0, "none"
        first_kind = "none"
        for q in small:
            if q >= p:
                break
            if d % q not in roots[q]:
                continue
            first = first or q
            # Largest x < M in each nonzero root class of d mod q.
            xs = [M - 1 - (M - 1 - r) % q for r in roots[q][d % q]]
            assert len(xs) == 2
            assert all(0 < x < p for x in xs)
            assert all((d - x * x) % q == 0 for x in xs)
            if -p % q not in roots[q]:
                assert -B % q not in roots[q]
                assert p % q
                assert B % q
                tag = "raw"
            else:
                assert -B % q in roots[q]
                vals = [(d - x * x) // ((2 if x % 2 else 1) * q) for x in xs]
                if any(x % 2 for x in xs):
                    assert any(x % 2 and v < B for x, v in zip(xs, vals, strict=False))
                    tag = "odd"
                elif min(vals) <= B:
                    tag = "size"
                else:
                    tag = "none"
            if q == first:
                first_kind = tag
            if tag != "none":
                certificate, kind = q, tag
                break
        out.append((p, tuple(fs), int(rs), first, first_kind, certificate, kind))
    return out


################################################################
def margins() -> dict[str, object]:
    # Watkins high-range product with integer floor at 2 only;
    # for odd r >=7: 2 sqrt(r)/(r+1) < 2/3, and for r>=17 <1/2.
    # (r+1)^2-9r increasing for r>=7; (r+1)^2-16r increasing for r>=17.
    """Verify integer bounds for the class number estimates."""
    assert (7 + 1) ** 2 > 9 * 7
    assert 2 * 7 + 2 - 9 > 0
    assert (17 + 1) ** 2 > 16 * 17
    assert 2 * 17 + 2 - 16 > 0
    assert isqrt(8) == 2
    product_floor = Fraction(1, 3) * Fraction(1, 3) * Fraction(1, 2) ** 3
    assert product_floor == Fraction(1, 72)
    assert Fraction(1000, 72) > 9
    assert 10**16 >= 1000 * 10**13
    assert Fraction(32, 4) < 1000  # 32/D < log D when log D >=1000
    lower_log2 = 2 * sum(
        (Fraction(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(4)), Fraction(0)
    )
    assert 722 * lower_log2 > 500
    # k>=4: B^(1/k)>=7, B>=4096 => g>2B^(3/4), g^3>54M^2.
    assert 8 * 8 > 54
    return {
        "high_range_product_floor": "1/72",
        "high_range_coefficient_floor": "125/9",
        "class_upper_coefficient": 9,
        "log_discriminant_cutoff": 1000,
        "k_ge_4_sufficient_B": 4096,
        "integer_p_cutoff": "2^721",
    }


# --- Entry point --- #
################################################################
def main(limit: int, cap: int) -> dict[str, object]:
    """Require agreement and summarize the split certificates."""
    a = method_a(limit, cap)
    b = method_b(limit, cap)
    assert a == b
    digest = hashlib.sha256(
        (json.dumps(a, separators=(",", ":")) + "\n").encode()
    ).hexdigest()
    return {
        "limit": limit,
        "cap": cap,
        "eligible": len(a),
        "residual_semiprime_count": sum(r[2] for r in a),
        "max_least_split": max(([r[3], r[0]] for r in a), default=[]),
        "max_residual_least_split": max(([r[3], r[0]] for r in a if r[2]), default=[]),
        "max_certificate": max(([r[5], r[0]] for r in a), default=[]),
        "certificate_counts": dict(Counter(r[6] for r in a)),
        "no_split_in_cap": [r[0] for r in a if not r[3]],
        "no_certificate_in_cap": [r[0] for r in a if not r[5]],
        "first_split_failures": [list(r) for r in a if r[4] == "none"],
        "row_sha256": digest,
        "margins": margins(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1000000)
    parser.add_argument("--cap", type=int, default=1000)
    args = parser.parse_args()
    if args.limit < 17 or args.cap < 3:
        parser.error("limit >=17 and cap >=3 required")
    print(json.dumps(main(args.limit, args.cap), indent=2, sort_keys=True))
