"""Verify the complete finite exclusion certificate using exact Python integers."""

# --- Imports --- #
import csv
import hashlib
import sys
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path

# --- Helpers --- #


################################################################
@lru_cache(None)
def prime(p: int) -> bool:
    """Test whether p is an odd prime by trial division."""
    if p < 3 or p % 2 == 0:
        return False
    return all(p % d for d in range(3, isqrt(p) + 1, 2))


################################################################
@lru_cache(None)
def root(p: int) -> int:
    """Return one for inert primes or a checked square root of minus one."""
    if not prime(p):
        raise ValueError(("composite", p))
    if p % 4 == 3:
        return 1
    g = 2
    while pow(g, (p - 1) // 2, p) != p - 1:
        g += 1
    i = pow(g, (p - 1) // 4, p)
    if i * i % p != p - 1:
        raise ValueError("root")
    return i


# --- Verification --- #


################################################################
def verify(path: Path | str, N: int = 1_000_000, R: int = 256) -> dict[str, object]:
    """Check CSV coverage and both nonresidue witnesses at each selected index."""
    # Use the exact integer factorial quotient rather than either modular recurrence.
    L = [factorial(2 * r) // (2**r * factorial(r)) for r in range(R + 1)]
    missing = []
    count = 0
    max_r = 0
    atmax: list[list[int | str]] = []
    with Path(path).open(newline="") as f:
        rows = csv.DictReader(f)
        for n in range(4, N + 1):
            row = next(rows)
            p, r = map(int, (row["p"], row["r"]))
            s = row["side"]
            if int(row["n"]) != n:
                raise ValueError("index coverage")
            if p == 0:
                if r != 0 or s != "-":
                    raise ValueError("missing row format")
                missing.append(n)
                continue
            if not (
                1 <= r <= R
                and p > 2 * r + 1
                and s in ("U", "L")
                and p == 2 * (n - r if s == "U" else n + r) + 1
            ):
                raise ValueError("geometry")
            i = root(p)
            q = L[r] % p
            t = pow(2, r, p)
            if q == 0:
                raise ValueError("unit")
            if s == "L":
                a, b = q * (q + i * t), q * (q - i * t)
            else:
                a, b = t * (t + i * q), t * (t - i * q)
            if (
                pow(a % p, (p - 1) // 2, p) != p - 1
                or pow(b % p, (p - 1) // 2, p) != p - 1
            ):
                raise ValueError(("not a witness", n, p))
            count += 1
            if r > max_r:
                max_r = r
                atmax = []
            if r == max_r:
                atmax.append([n, p, s])
        if next(rows, None) is not None:
            raise ValueError("extra rows")
    if missing != [4, 5, 7] or any(
        factorial(n) + 1 != m * m for n, m in [(4, 5), (5, 11), (7, 71)]
    ):
        raise ValueError(("unexpected misses", missing))
    return {
        "max_index": N,
        "max_radius": R,
        "verified": count,
        "missing": missing,
        "max_selected_radius": max_r,
        "at_max": atmax,
        "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(),
    }


# --- Entry point --- #
if __name__ == "__main__":
    import json

    print(json.dumps(verify(sys.argv[1]), indent=2))
