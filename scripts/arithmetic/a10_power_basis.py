"""A10.57-58. Find the minimum extra prime-power tests in the signed windows.

The shift convention is W^2 = m + c. Compare direct quartic enumeration
with independent enumeration of roots of n!+1 and square residues. Both
methods test the actual factorial target at every available prime power.
An additional control table records simple odd roots and 2-adic branches
for the lower-bound arguments about unrestricted prime powers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path
from typing import Any

Pair = tuple[int, int]
Table = dict[Pair, tuple[int, ...]]
CONTROLS = ((8, 7), (10, 9), (13, 12), (17, 16), (28, 27), (8, -7), (8, -6), (23, -22))


def require(condition: bool, reason: str) -> None:
    """Keep every audit check active with Python optimization enabled."""
    if not condition:
        raise ValueError(reason)


def is_prime(p: int) -> bool:
    """Trial primality for the first computation."""
    return p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))


def direct(n_max: int, bound: int, signed: bool) -> Table:
    """Enumerate all quartic roots using exact integer factorials."""
    rows: Table = {}
    for n in range(8, n_max + 1):
        target = factorial(n) + 1
        primes = [p for p in range(2, n + 1) if is_prime(p)]
        powers = []
        for p in primes:
            power = p * p
            while power <= bound:
                powers.append(power)
                power *= p
        for c in range(1 - n if signed else 2, n):
            if abs(c) < 2:
                continue
            if c > 0 and any(isqrt(t) ** 2 == t for t in (c - 1, c + 1)):
                continue
            if any(
                all(((w * w - c) ** 2 - target) % p for w in range(p)) for p in primes
            ):
                continue
            rows[n, c] = tuple(
                m
                for m in sorted(powers)
                if all(((w * w - c) ** 2 - target) % m for w in range(m))
            )
    return rows


def images(n_max: int, bound: int, signed: bool) -> Table:
    """Sieve primes and intersect allowed shifts from two square residue sets."""
    primes = set(range(2, n_max + 1))
    for p in range(2, n_max + 1):
        if p in primes:
            primes.difference_update(range(2 * p, n_max + 1, p))
    powers = {}
    for m in range(4, bound + 1):
        divisors = [p for p in primes if m % p == 0]
        if len(divisors) == 1 and m not in primes:
            powers[m] = divisors[0]
    special = {u * u + sign for u in range(1, n_max + 1) for sign in (-1, 1)}
    rows: Table = {}
    for n in range(8, n_max + 1):
        allowed = set(range(2, n)) - special
        if signed:
            allowed.update(-s for s in range(2, n))
        available = {p for p in primes if p <= n}
        power_list = [m for m, p in powers.items() if p <= n]
        residues = {}
        for m in available.union(power_list):
            product = 1
            for k in range(2, n + 1):
                product = product * k % m
            roots = [z for z in range(m) if (z * z - product - 1) % m == 0]
            squares = {pow(w, 2, m) for w in range(m)}
            residues[m] = {(a - z) % m for a in squares for z in roots}
        for p in available:
            allowed = {c for c in allowed if c % p in residues[p]}
        for c in allowed:
            rows[n, c] = tuple(m for m in power_list if c % m not in residues[m])
    return rows


def control(n: int, c: int, failures: tuple[int, ...]) -> dict[str, Any]:
    """Record simple-root or 2-adic witnesses excluding other prime bases."""
    simple = {}
    possible = []
    signs = [sign for sign in (-1, 1) if (c + sign) % 8 == 1]
    if not signs:
        possible.append(2)
    for p in range(3, n + 1, 2):
        if not is_prime(p):
            continue
        root = next(
            (w for w in range(1, p) if ((w * w - c) ** 2 - 1) % p == 0),
            None,
        )
        if root is None:
            possible.append(p)
        else:
            require(4 * root * (root * root - c) % p != 0, "singular odd root")
            simple[p] = root
    return {
        "n": n,
        "c": c,
        "odd_simple_roots_by_prime": simple,
        "signs_with_c_plus_sign_equal_to_1_mod_8": signs,
        "remaining_possible_prime_bases": possible,
        "failing_powers_up_to_window_bound": list(failures),
    }


def window(n_max: int, bound: int, signed: bool) -> dict[str, Any]:
    """Exhaustively compare the tables and solve the finite covering problem."""
    rows = direct(n_max, bound, signed)
    require(rows == images(n_max, bound, signed), "independent computations disagree")
    require(all(rows.values()), "some prime survivor has no power obstruction")
    extra: dict[str, Any] = {}
    if not signed:
        extended = direct(n_max, 49, signed)
        require(extended == images(n_max, 49, signed), "extended check disagrees")
        alternative = [9, 16, 25, 49]
        require(
            all(set(alternative).intersection(row) for row in extended.values()),
            "alternative basis fails",
        )
        extra["alternative_cover"] = alternative
    powers = sorted({v for values in rows.values() for v in values})
    optimal = []
    for size in range(1, len(powers) + 1):
        optimal = [
            list(basis)
            for basis in combinations(powers, size)
            if all(set(basis).intersection(row) for row in rows.values())
        ]
        if optimal:
            break
    require(bool(optimal), "no covering basis")
    payload = "".join(
        f"{n},{c}," + ",".join(map(str, values)) + "\n"
        for (n, c), values in sorted(rows.items())
    )
    require(any(values[0] == bound for values in rows.values()), "bound not tight")
    return {
        "n_inclusive": [8, n_max],
        "largest_power_considered": bound,
        "prime_survivors": len(rows),
        "positive_prime_survivors": sum(c > 0 for _, c in rows),
        "negative_prime_survivors": sum(c < 0 for _, c in rows),
        "surviving_shifts": sorted({c for _, c in rows}),
        "failing_powers_used_by_some_row": powers,
        "minimum_list_size_within_bound": len(optimal[0]),
        "all_minimum_size_lists_within_bound": optimal,
        "minimum_possible_largest_modulus": bound,
        "rows_sha256": hashlib.sha256(payload.encode("ascii")).hexdigest(),
        **extra,
        "controls": [
            control(n, c, rows[n, c]) for n, c in CONTROLS if (c < 0) == signed
        ],
    }


def main() -> int:
    """Write compact evidence for the two finite basis classifications."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path("docs/data/A10-power-basis.json")
    )
    args = parser.parse_args()
    result = {
        "schema": "A10-prime-power-bases-v1",
        "domain": "2 <= |c| < n, excluding positive c = u^2 +/- 1",
        "baseline": "all primes at most n",
        "availability": "an extra prime power is used when its prime base is at most n",
        "method_a": "trial prime division and direct quartic root enumeration",
        "method_b": "prime sieve, modular factorial, square and target root images",
        "comparison": "exact agreement on every prime survivor and failed power",
        "row_format": "ASCII n,c,ascending failing powers with LF, sorted by n then c",
        "positive": window(60, 32, False),
        "signed": window(72, 49, True),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
