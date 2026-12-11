"""Compare reciprocal pairs with direct necessary residue tests.
Import the sibling split census only for its prime sieve.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from fractions import Fraction
from math import prod

from exceptional_split_closeout import sieve


# --- Arithmetic checks --- #
################################################################
def check(limit: int) -> dict[str, object]:
    """Compare inverse pairs with direct quadratic roots."""
    rows = []
    for q in sieve(limit):
        if q == 2:
            continue
        squares = {x * x % q for x in range(1, q)}
        T = set(range(1, (q + 1) // 2, 2))
        pairs = {
            tuple(sorted((t, pow(t, -1, q))))
            for t in T
            if t != 1 and pow(t, -1, q) in T and 2 * t % q in squares
        }
        allowed = {
            p
            for p in range(1, q)
            if (p * (p + 2) % q not in squares and p * (p + 2) % q != 0)
            or (p == q - 2 and 2 % q in squares)
        }
        allowed |= {(-(t + u) * pow(2, -1, q) - 1) % q for t, u in pairs}
        direct = set()
        for p in range(1, q):
            d = p * (p + 2) % q
            if d == 0:
                if 2 % q in squares:
                    direct.add(p)
            elif d not in squares:
                direct.add(p)
            elif -p % q in squares:
                hs = [h for h in range(1, q) if (h * (2 * (p + 1) - h) - 1) % q == 0]
                assert len(hs) == 2
                if all(h % 2 == 0 and 2 * h > q for h in hs):
                    direct.add(p)
        assert direct == allowed
        assert len(allowed) == (q - 1) // 2 + int(2 % q in squares) + len(pairs)
        assert 8 * len(allowed) <= 5 * q + 1
        rows.append((q, len(allowed), len(pairs), sorted(allowed)))
    q67 = [row for row in rows if row[0] <= 67]
    density = Fraction(prod(row[1] for row in q67), prod(row[0] for row in q67))
    digest = hashlib.sha256(
        (json.dumps(rows, separators=(",", ":")) + "\n").encode()
    ).hexdigest()
    return {
        "limit": limit,
        "primes": len(rows),
        "nonzero_residues": sum(r[0] - 1 for r in rows),
        "allowed_split_pairs": sum(r[2] for r in rows),
        "first_prime_allowing_split": next((r[0] for r in rows if r[2]), None),
        "crt_density_through_min_67_limit": str(density),
        "row_sha256": digest,
        "counts_through_67": [list(row[:3]) for row in q67],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1000)
    args = parser.parse_args()
    print(json.dumps(check(args.limit), indent=2, sort_keys=True))
