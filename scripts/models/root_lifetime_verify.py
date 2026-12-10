"""Independent exact checks of the eight-step witness and prime-window bound."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path
from typing import Any


def egcd(a: int, b: int) -> tuple[int, int]:
    """Return gcd and a Bezout coefficient for a."""
    r, s, x, y = a, b, 1, 0
    while s:
        q, t = divmod(r, s)
        r, s, x, y = s, t, y, x - q * y
    return r, x


def direct_blocks(m: int, n: int) -> dict[int, int]:
    """Factor the actual integer by successive trial division."""
    result = {}
    for p in range(2, n + 1):
        b = 1
        while m % p == 0:
            m //= p
            b *= p
        if b > 1:
            result[p] = b
    assert m == 1
    return result


def modulus(n: int) -> int:
    """Return the normalized factorial."""
    return factorial(n) // 4


def check_witness(record: dict[str, Any]) -> int:
    """Rebuild independently via iterative mixed-radix CRT."""
    n = int(record["modulus_index"])
    m = modulus(n)
    blocks = direct_blocks(m, n)
    chosen = set(record["chosen_primes"])
    assert len(chosen) == len(record["chosen_primes"]) and chosen <= blocks.keys()
    r, current = 0, 1
    for p, b in blocks.items():
        g, u = egcd(current, b)
        assert g == 1
        t = ((b - 1 if p in chosen else 0) - r) * u % b
        r += current * t
        current *= b
    assert current == m
    r = min(r, m - 1 - r)
    assert r > 0 and sha256(str(r).encode()).hexdigest() == record["root_sha256"]
    assert len(str(r)) == record["root_digits"]
    z = r * (r + 1)
    target, h, d = (int(record[key]) for key in ("target", "anchor", "death"))
    assert modulus(target - 1) <= z < modulus(target)
    assert modulus(h - 1) ** 2 < modulus(target) <= modulus(h) ** 2
    assert r < modulus(h)
    assert all(z % modulus(j) == 0 for j in range(h, d)) and z % modulus(d) != 0
    assert d - h == record["delay"] and d <= target
    assert (z // modulus(d - 1)) % d == record["failure_remainder"]
    assert (m // r).bit_length() - 1 == record["deficit_bits_floor"]
    return r


def check_windows(last: int) -> dict[str, int]:
    """Compare the Wilson formula and direct exact CRT for eligible subsets."""
    subsets = exceptional = nonexceptional = 0
    n_with_roots = 0
    f = factorial(24)
    for n in range(25, last + 1):
        f *= n
        m = f // 4
        h = 0
        while n - (h + 1) > max(n // 2, 24 * factorial(h + 1), 4):
            h += 1
        ps = [
            p
            for p in range(n - h, n + 1)
            if p >= 5 and all(p % k for k in range(2, isqrt(p) + 1))
        ]
        if ps:
            n_with_roots += 1
        for size in range(1, len(ps) + 1):
            for selected in combinations(ps, size):
                d = n - min(selected)
                assert n - d > 24 * factorial(d) and 2 * min(selected) > n
                x = sum(-(m // p) * pow(m // p, -1, p) for p in selected) % m
                fsum = sum(
                    (
                        Fraction(4 * pow(factorial(n - p), -1, p) % p, p)
                        for p in selected
                    ),
                    Fraction(0),
                ) % 1
                assert Fraction(x, m) == fsum
                r = min(x, m - 1 - x)
                assert r > 0 and m <= 6 * n * r
                subsets += 1
                if d >= 3 and d != 4:
                    assert m <= 4 * factorial(d) * r
                    nonexceptional += 1
                else:
                    exceptional += 1
    return {
        "last_index": last,
        "indices_with_nonempty_window": n_with_roots,
        "subsets": subsets,
        "exceptional": exceptional,
        "nonexceptional": nonexceptional,
    }


def main() -> None:
    """Verify a certificate and run the deterministic finite window checks."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("certificate", type=Path)
    ap.add_argument("--last-window", type=int, default=2000)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text(encoding="utf-8"))
    r = check_witness(data)
    print("Verified root SHA-256:", sha256(str(r).encode()).hexdigest())
    print("Window checks:", check_windows(args.last_window))


if __name__ == "__main__":
    main()
