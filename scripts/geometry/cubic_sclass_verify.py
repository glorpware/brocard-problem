#!/usr/bin/env python3
"""Replay the one-sided class-group certificate without producer imports.

Uses exact factorial cube removal, trial primality, multiplication-matrix
norms, direct residue evaluation and set-valued low-pivot elimination.
The exceptional n=9 lower bound is separately checked by exact arithmetic.
"""

# --- Imports --- #
import argparse
import json
from math import factorial, gcd, isqrt
from pathlib import Path
from typing import Any  # Rows come from mixed JSON certificate records.


# --- Arithmetic checks --- #
################################################################
def require(ok: object, message: str) -> None:
    """Reject a failed replay with context."""
    if not ok:
        raise ValueError(message)


################################################################
def trial_primes(B: int) -> list[int]:
    """Enumerate primes by trial division."""
    return [p for p in range(2, B + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


################################################################
def determinant(M: list[list[int]]) -> int:
    """Evaluate a three-dimensional multiplication determinant."""
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


################################################################
def replay(row: dict[str, Any]) -> dict[str, int]:
    """Reconstruct the labels and binary rank for one row."""
    n = row["n"]
    require(8 <= n <= 12, "index outside scope")
    d = factorial(n)
    a = b = 1
    for p in trial_primes(n):
        while d % (p**3) == 0:
            d //= p**3
        if d % (p * p) == 0:
            b *= p
        elif d % p == 0:
            a *= p
    B = 2 * a * b
    require(
        d == a * b * b and (a, b, d, B) == tuple(row[k] for k in ("a", "b", "d", "B")),
        "kernel or Minkowski bound",
    )
    ps = trial_primes(B)
    # Rebuild generator labels via forward cubic residues, not producer indexing.
    roots = {p: [r for r in range(p) if (r * r * r - d) % p == 0] for p in ps if p > n}
    labels = {(p, r) for p, rs in roots.items() for r in rs}
    pivots = {}
    for rel in row["relations"]:
        if len(rel) == 2 and rel[0] == "rational_prime":
            p = rel[1]
            require(p in roots and len(roots[p]) == 3, "bad split-prime relation")
            support = {(p, r) for r in roots[p]}
        else:
            require(len(rel) == 3 and rel[0] == "linear", "bad relation format")
            x, y = rel[1:]
            require(
                gcd(x, y) == 1
                and 1 <= y <= row["y_cap"]
                and 1 <= abs(x) <= row["x_cap"],
                "bad primitive element",
            )
            # Columns are multiplication of 1,t,t^2 by x+y*t.
            N = abs(determinant([[x, 0, d * y], [y, x, 0], [0, y, x]]))
            require(N > 0, "zero norm")
            rem = N
            support = set()
            for p in ps:
                if p > rem:
                    break
                e = 0
                while rem % p == 0:
                    rem //= p
                    e += 1
                if e and p > n:
                    hits = [r for r in roots[p] if (x + y * r) % p == 0]
                    require(len(hits) == 1, "nonunique linear residue")
                    if e % 2:
                        support.add((p, hits[0]))
            require(rem == 1, "norm outside smoothness bound")
        # Distinct pivot ordering and representation from producer.
        while support:
            k = min(support)
            if k not in pivots:
                pivots[k] = support
                break
            support = support.symmetric_difference(pivots[k])
        else:
            raise ValueError("submitted relation is dependent")
    rank = len(pivots)
    dim = len(labels) - rank
    require(
        row["columns"] == len(labels)
        and row["rank"] == rank
        and row["full_rank"] == (dim == 0),
        "reported rank inconsistent",
    )
    return {
        "n": n,
        "columns": len(labels),
        "rank": rank,
        "upper_bound_mod2_dimension": dim,
    }


################################################################
def positive_control() -> dict[str, object]:
    # beta=169-24*t in Q(cuberoot(210)); all local proofs in the note.
    """Check the exceptional norm example."""
    d = 210
    x = 169
    y = -24
    N = determinant([[x, 0, d * y], [y, x, 0], [0, y, x]])
    require(N == 1387**2 == (19 * 73) ** 2 and gcd(x, y) == 1, "norm control")
    require(
        169 == 13**2 and 24 % 8 == 0 and 24 * 6 < 169 and 210 < 6**3,
        "local and real control",
    )
    require(all(d % p == 0 and x % p for p in (2, 3, 5, 7)), "S-prime control")
    require(
        d % 11 == 1**3 % 11
        and (x + y) % 11 == 2
        and all(r * r % 11 != 2 for r in range(11)),
        "nonsquare residue",
    )
    F = factorial(9)
    z = isqrt(F + 1)
    require(z * z < F + 1 < (z + 1) ** 2, "n=9 nonsolution")
    return {
        "n": 9,
        "beta": [x, y],
        "norm": N,
        "norm_factors": [19, 73],
        "nonsquare_residue": [11, 1, 2],
        "lower_bound_mod2_dimension": 1,
        "factorial_square_bracket": [z, z + 1],
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Verify the supplied certificates and positive control."""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate", type=Path)
    args = p.parse_args()
    cert = json.loads(args.certificate.read_text())
    rows = [replay(r) for r in cert["rows"]]
    require([r["n"] for r in rows] == list(range(8, 13)), "incomplete default range")
    control = positive_control()
    expected = {8: 0, 9: 1, 10: 0, 11: 0, 12: 0}
    require(
        all(r["upper_bound_mod2_dimension"] == expected[r["n"]] for r in rows),
        "unexpected certificate dimensions",
    )
    print(
        json.dumps(
            {"rows": rows, "positive_control": control, "result": "passed"},
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
