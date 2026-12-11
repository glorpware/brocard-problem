#!/usr/bin/env python3
"""Exact three-offset correlation checks and certified large-prime triples.
A: Proth certificate, common sqrt(2) algebra and character relations.
B: full Lucas certificate, separate quadratic quotient-ring tests.
Run without -O. Existing prime certificate bases are from A8.67.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path
from typing import TypedDict

# --- Configuration --- #
CERTS = [
    (30, 5, 5),
    (36, 11, 22),
    (41, 5, 5),
    (66, 5, 10),
    (189, 5, 10),
    (201, 5, 5),
    (209, 5, 7),
    (276, 11, 19),
    (353, 5, 5),
    (408, 11, 11),
    (438, 5, 5),
    (534, 5, 5),
    (2208, 11, 11),
    (2816, 7, 13),
    (3168, 11, 11),
    (3189, 5, 5),
    (3912, 11, 11),
]


# --- Arithmetic checks --- #
################################################################
def mul_s(x: tuple[int, int], y: tuple[int, int], p: int) -> tuple[int, int]:
    """Multiply two quadratic extension elements."""
    a, b = x
    c, d = y
    return ((a * c + 2 * b * d) % p, (a * d + b * c) % p)


################################################################
def exp_s(x: tuple[int, int], e: int, p: int) -> tuple[int, int]:
    """Exponentiate in the quadratic extension."""
    y = (1, 0)
    while e:
        if e & 1:
            y = mul_s(y, x, p)
        x = mul_s(x, x, p)
        e //= 2
    return y


################################################################
def has_target(a: int, b: int, target: int, p: int) -> bool:
    # Exists s^2=2 with a+b*s=target (p known split for this branch).
    """Test whether either conjugate attains the target."""
    return (a - target) ** 2 % p == 2 * b * b % p


################################################################
def method_a(p: int) -> tuple[bool, ...]:
    """Check offsets by quadratic splitting."""
    assert p > 3
    split = pow(2, (p - 1) // 2, p) == 1
    if p % 3 == 2:
        return (False, not split, not split)
    c = pow(2, (p - 1) // 3, p)
    if not split:
        return (c != 1, True, True)
    a, b = exp_s(((p + 1) // 2, (p + 1) // 2), (p - 1) // 3, p)
    return (c != 1, not has_target(a, b, 1, p), not has_target(a, b, c * c % p, p))


################################################################
def exp_y(e: int, p: int, c: int) -> tuple[int, int]:
    # Quotient by Y^2-Y-c; here c=Wilson residue divided by four.
    """Power the residue of the polynomial variable."""
    a, b = 1, 0
    u, v = 0, 1
    while e:
        if e & 1:
            a, b = (a * u + c * b * v) % p, (a * v + b * u + b * v) % p
        u, v = (u * u + c * v * v) % p, (2 * u * v + v * v) % p
        e //= 2
    return a, b


################################################################
def common(a: int, b: int, c: int, p: int) -> bool:
    """Test for a shared root in the quotient algebra."""
    a %= p
    b %= p
    if b == 0:
        return a == 0
    return (a * a + a * b - c * b * b) % p == 0


################################################################
def method_b(p: int) -> tuple[bool, ...]:
    """Recheck offsets by polynomial reduction."""
    out = []
    for r in (-1, 1, -pow(2, -1, p)):
        c = r * pow(4, -1, p) % p
        a, b = exp_y(p, p, c)
        if not common(a, b - 1, c, p):
            out.append(True)
            continue
        if p % 3 == 2:
            out.append(False)
            continue
        a, b = exp_y((p - 1) // 3, p, c)
        out.append(not common(a - 1, b, c, p))
    return tuple(out)


################################################################
def proth(m: int, a: int) -> int:
    """Verify a Proth witness and return the prime."""
    p = 3 * (1 << m) + 1
    assert m >= 2
    assert (1 << m) > 3
    assert pow(a, (p - 1) // 2, p) == p - 1
    return p


################################################################
def lucas(m: int, a: int) -> int:
    """Verify a Lucas witness and return the prime."""
    p = 3 * (1 << m) + 1
    assert pow(a, p - 1, p) == 1
    assert all(gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q in (2, 3))
    return p


################################################################
def small_primes(n: int) -> list[int]:
    """List test primes starting at five."""
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if s[p]:
            s[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(5, n + 1) if s[p]]


################################################################
def brute(p: int) -> tuple[bool, ...]:
    """Test the three offsets by exhaustive residues."""
    image = {4 * (pow(t, 6, p) - pow(t, 3, p)) % p for t in range(p)}
    return tuple(c % p not in image for c in (-1, 1, -pow(2, -1, p)))


# --- Types --- #
################################################################
class OffsetRecord(TypedDict):
    """Exclusions certified by two primality witnesses."""

    m: int
    proth_base: int
    lucas_base: int
    excluded_offsets: list[int]
    new_offsets: list[int]


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare small cases and record certified large exclusions."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--small", type=int, default=2000)
    ap.add_argument("--output")
    args = ap.parse_args()
    patterns: dict[str, int] = {}
    for p in small_primes(args.small):
        a = method_a(p)
        b = method_b(p)
        c = brute(p)
        assert a == b == c
        assert sum(a) != 1
        key = "".join(str(int(x)) for x in a)
        patterns[key] = patterns.get(key, 0) + 1
    rows: list[OffsetRecord] = []
    for m, pa, la in CERTS:
        p = proth(m, pa)
        assert p == lucas(m, la)
        a = method_a(p)
        b = method_b(p)
        assert a == b
        assert sum(a) != 1
        offsets = [i + 1 for i, v in enumerate(a) if v]
        # For all selected p, 2 is a square; all three ordinary discriminants
        # 0, 2, 1/2 are squares, so none of these are ordinary square witnesses.
        assert pow(2, (p - 1) // 2, p) == 1
        rows.append(
            {
                "m": m,
                "proth_base": pa,
                "lucas_base": la,
                "excluded_offsets": offsets,
                "new_offsets": [i for i in offsets if i != 1],
            }
        )
    data = {
        "small_prime_bound": args.small,
        "small_prime_count": sum(patterns.values()),
        "small_patterns": patterns,
        "rows": rows,
        "old_offset_one_exclusions": sum(1 in r["excluded_offsets"] for r in rows),
        "new_exclusions": sum(len(r["new_offsets"]) for r in rows),
        "new_exclusions_above_10e15_plus_40000": sum(
            len(r["new_offsets"])
            for r in rows
            if 3 * (1 << r["m"]) - 2 > 10**15 + 40000
        ),
    }
    payload = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    print(payload, end="")
    print("SHA256", hashlib.sha256(payload.encode()).hexdigest())


if __name__ == "__main__":
    main()
