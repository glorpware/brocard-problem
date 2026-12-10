#!/usr/bin/env python3
"""Independent exact audit of U3 selected certificates (stdlib only)."""

# --- Imports --- #
import csv
import hashlib
import json
import sys
from functools import cache
from math import factorial, isqrt
from pathlib import Path

# --- Configuration --- #
N = 1_000_000
R = 256


# --- Helpers --- #


################################################################
def verify(path: Path | str) -> dict[str, object]:
    """Audit all selected witnesses and hash their canonical packed encoding."""
    pmax = 2 * (N + R) + 1
    sieve = bytearray(b"\1") * (pmax + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(pmax) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\0" * ((pmax - p * p) // p + 1)

    ################################################################
    @cache
    def root(p: int) -> int:
        """Return the multiplier for the prime's two possible factorial residues."""
        if p % 4 == 3:
            return 1
        g = 2
        while pow(g, (p - 1) // 2, p) != p - 1:
            g += 1
        i = pow(g, (p - 1) // 4, p)
        if i * i % p != p - 1:
            raise ValueError(("root", p))
        return i

    L = [factorial(2 * r) // (2**r * factorial(r)) for r in range(R + 1)]
    packed = bytearray()
    missing = []
    checked = 0
    max_r = 0
    hardest: list[list[int | str]] = []
    with Path(path).open(newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != ["n", "p", "r", "side"]:
            raise ValueError("header")
        for n in range(4, N + 1):
            row = next(rows)
            p, r = int(row["p"]), int(row["r"])
            s = row["side"]
            if int(row["n"]) != n:
                raise ValueError(("coverage", n))
            if p == 0:
                if r != 0 or s != "-":
                    raise ValueError(("empty record", n))
                missing.append(n)
                packed.append(0)
                continue
            if not (
                1 <= r <= R
                and 2 * r + 1 < p <= pmax
                and sieve[p]
                and s in ("L", "U")
                and p == 2 * (n - r if s == "U" else n + r) + 1
            ):
                raise ValueError(("geometry/primality", n, p, r, s))
            a = L[r] % p
            b = pow(2, r, p)
            i = root(p)
            if a == 0 or b == 0:
                raise ValueError("nonunit")
            # Construct the two factorial residues directly.
            f0 = i * b * pow(a, -1, p) % p if s == "L" else i * a * pow(b, -1, p) % p
            if any(
                pow((1 + sign * f0) % p, (p - 1) // 2, p) != p - 1 for sign in (-1, 1)
            ):
                raise ValueError(("not a witness", n, p, r, s))
            v = 2 * r + (s == "U")
            if v < 128:
                packed.append(v)
            else:
                packed.extend((128 | (v & 127), v >> 7))
            checked += 1
            if r > max_r:
                max_r = r
                hardest = []
            if r == max_r:
                hardest.append([n, p, s])
        if next(rows, None) is not None:
            raise ValueError("extra rows")
    if missing != [4, 5, 7] or any(
        factorial(n) + 1 != m * m for n, m in [(4, 5), (5, 11), (7, 71)]
    ):
        raise ValueError(("missing", missing))
    return {
        "verified": checked,
        "missing": missing,
        "max_selected_radius": max_r,
        "at_max": hardest,
        "csv_sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(),
        "packed_bytes": len(packed),
        "packed_sha256": hashlib.sha256(packed).hexdigest(),
        "chunk_sha256": [
            hashlib.sha256(packed[j : j + 100000]).hexdigest()
            for j in range(0, len(packed), 100000)
        ],
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(verify(sys.argv[1]), indent=2))
