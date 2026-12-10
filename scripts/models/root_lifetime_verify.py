"""Independent exact checks of the eight-step witness and prime-window bound."""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path
from typing import TypedDict, TypeGuard

# --- Types --- #


################################################################
class Witness(TypedDict):
    """Data needed to reconstruct and verify a prime-window root witness."""

    modulus_index: int
    chosen_primes: list[int]
    root_sha256: str
    root_digits: int
    target: int
    anchor: int
    death: int
    delay: int
    failure_remainder: int
    deficit_bits_floor: int


# --- Helpers --- #


################################################################
def _is_witness(data: object) -> TypeGuard[Witness]:
    """Check JSON field types before evaluating the certificate."""
    if not isinstance(data, dict):
        return False
    chosen = data.get("chosen_primes")
    return (
        isinstance(chosen, list)
        and all(type(p) is int for p in chosen)
        and isinstance(data.get("root_sha256"), str)
        and all(
            type(data.get(k)) is int
            for k in (
                "modulus_index",
                "root_digits",
                "target",
                "anchor",
                "death",
                "delay",
                "failure_remainder",
                "deficit_bits_floor",
            )
        )
    )


################################################################
def _require(valid: bool, message: str) -> None:
    """Reject an invalid arithmetic check in every interpreter mode."""
    # Fix: assertions disappear under -O, allowing a corrupted witness to pass.
    if not valid:
        raise ValueError(message)


################################################################
def egcd(a: int, b: int) -> tuple[int, int]:
    """Return gcd and a Bezout coefficient for a."""
    r, s, x, y = a, b, 1, 0
    while s:
        q, t = divmod(r, s)
        r, s, x, y = s, t, y, x - q * y
    return r, x


################################################################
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
    _require(m == 1, "incomplete prime factorization")
    return result


################################################################
def modulus(n: int) -> int:
    """Return the normalized factorial."""
    return factorial(n) // 4


################################################################
def check_witness(record: Witness) -> int:
    """Rebuild independently via iterative mixed-radix CRT."""
    n = record["modulus_index"]
    _require(n >= 4, "modulus index below four")
    m = modulus(n)
    blocks = direct_blocks(m, n)
    chosen = set(record["chosen_primes"])
    _require(len(chosen) == len(record["chosen_primes"]), "duplicate chosen prime")
    _require(chosen <= blocks.keys(), "unknown prime block")
    r, current = 0, 1
    for p, b in blocks.items():
        g, u = egcd(current, b)
        _require(g == 1, "noncoprime prime-power blocks")
        t = ((b - 1 if p in chosen else 0) - r) * u % b
        r += current * t
        current *= b
    _require(current == m, "incomplete CRT modulus")
    r = min(r, m - 1 - r)
    _require(r > 0, "zero root")
    _require(
        sha256(str(r).encode()).hexdigest() == record["root_sha256"],
        "root hash mismatch",
    )
    _require(len(str(r)) == record["root_digits"], "root digit count mismatch")
    z = r * (r + 1)
    target, h, d = record["target"], record["anchor"], record["death"]
    _require(4 <= h < d <= target, "invalid witness indices")
    _require(modulus(target - 1) <= z < modulus(target), "incorrect target")
    _require(
        modulus(h - 1) ** 2 < modulus(target) <= modulus(h) ** 2, "incorrect anchor"
    )
    _require(r < modulus(h), "root outside anchor range")
    _require(
        all(z % modulus(j) == 0 for j in range(h, d)),
        "root died before the recorded index",
    )
    _require(z % modulus(d) != 0, "root survives its recorded death")
    _require(d - h == record["delay"], "incorrect delay")
    _require(
        (z // modulus(d - 1)) % d == record["failure_remainder"],
        "incorrect failure remainder",
    )
    _require(
        (m // r).bit_length() - 1 == record["deficit_bits_floor"],
        "incorrect root deficit",
    )
    return r


################################################################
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
                _require(n - d > 24 * factorial(d), "invalid prime-window length")
                _require(2 * min(selected) > n, "prime outside terminal band")
                x = sum(-(m // p) * pow(m // p, -1, p) for p in selected) % m
                fsum = (
                    sum(
                        (
                            Fraction(4 * pow(factorial(n - p), -1, p) % p, p)
                            for p in selected
                        ),
                        Fraction(0),
                    )
                    % 1
                )
                _require(Fraction(x, m) == fsum, "Wilson and CRT roots disagree")
                r = min(x, m - 1 - x)
                _require(r > 0, "zero prime-window root")
                _require(m <= 6 * n * r, "prime-window lower bound failed")
                subsets += 1
                if d >= 3 and d != 4:
                    _require(
                        m <= 4 * factorial(d) * r, "nonexceptional lower bound failed"
                    )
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


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify a certificate and run the deterministic finite window checks."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("certificate", type=Path)
    ap.add_argument("--last-window", type=int, default=2000)
    args = ap.parse_args()
    data: object = json.loads(args.certificate.read_text(encoding="utf-8"))
    if not _is_witness(data):
        raise ValueError("invalid root witness fields")
    r = check_witness(data)
    print("Verified root SHA-256:", sha256(str(r).encode()).hexdigest())
    print("Window checks:", check_windows(args.last_window))


if __name__ == "__main__":
    main()
