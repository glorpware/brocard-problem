"""Independently verify the finite A10 lower-square-window prime witnesses.

For every prime p <= limit with p = 5 or 7 modulo 8, find the least odd
prime q <= witness_limit for which both -p and -p-2 are nonsquares modulo q.
Zero belongs to the square-residue set and can never supply a witness.

This program uses trial division for primality and explicitly enumerated
square-residue sets. It imports no arithmetic from the companion implementation
and uses neither a sieve nor Euler's criterion. The canonical certificate is
ASCII text with one ``p,q\n`` row per prime p, in increasing order, no header.

The output is a finite prime-only computation. It does not test factorials,
assume GRH, or prove an unrestricted Brocard classification. The separate
written argument combines this finite coverage with a conditional analytic tail.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from collections.abc import Sequence
from math import isqrt
from pathlib import Path
from typing import Any

WitnessRow = tuple[int, int]


def is_prime_trial(value: int) -> bool:
    """Decide primality by exact trial division, without a prime sieve."""
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))


def scan(limit: int, witness_limit: int) -> list[WitnessRow]:
    """Return every canonical prime/witness row or raise on incomplete coverage."""
    if limit < 0:
        raise ValueError("The prime limit must be nonnegative")
    if witness_limit < 3:
        raise ValueError("The witness limit must be at least 3")
    residue_sets = [
        (q, {root * root % q for root in range(q)})
        for q in range(3, witness_limit + 1, 2)
        if is_prime_trial(q)
    ]
    rows = []
    for p in range(5, limit + 1, 2):
        if p % 8 not in (5, 7) or not is_prime_trial(p):
            continue
        for q, squares in residue_sets:
            if (-p) % q not in squares and (-p - 2) % q not in squares:
                rows.append((p, q))
                break
        else:
            raise ValueError(
                f"No simultaneous nonsquare witness for p={p} "
                f"among odd primes q <= {witness_limit}; coverage is incomplete"
            )
    return rows


def canonical_rows(rows: Sequence[WitnessRow]) -> bytes:
    """Serialize complete rows as ASCII p,q lines, with no header."""
    return "".join(f"{p},{q}\n" for p, q in rows).encode("ascii")


def summarize(
    rows: Sequence[WitnessRow], limit: int, witness_limit: int
) -> dict[str, Any]:
    """Describe the complete finite scan, retaining all exceptional small primes."""
    histogram = Counter(q for _, q in rows)
    return {
        "method": "trial-division primality and explicit square-residue sets",
        "prime_limit_inclusive": limit,
        "witness_limit_inclusive": witness_limit,
        "prime_residues_mod_8": [5, 7],
        "prime_count": len(rows),
        "largest_least_witness": max(histogram, default=None),
        "exceptions_q_ge_p": [[p, q] for p, q in rows if q >= p],
        "least_witness_histogram": dict(sorted(histogram.items())),
        "canonical_rows_format": "ASCII p,q\\n; ascending p; no header",
        "canonical_rows_sha256": hashlib.sha256(canonical_rows(rows)).hexdigest(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "finite prime-only scan; no factorial or analytic assertion",
    }


def main(argv: Sequence[str] | None = None) -> None:
    """Run the independent finite scan and optionally save its exact certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=65_535)
    parser.add_argument("--witness-limit", type=int, default=1000)
    parser.add_argument(
        "--rows", type=Path, help="Write canonical CSV without a header"
    )
    parser.add_argument("--output", type=Path, help="Write the compact JSON report")
    args = parser.parse_args(argv)
    try:
        rows = scan(args.limit, args.witness_limit)
    except ValueError as exc:
        parser.error(str(exc))
    report = summarize(rows, args.limit, args.witness_limit)
    if args.rows is not None:
        args.rows.parent.mkdir(parents=True, exist_ok=True)
        args.rows.write_bytes(canonical_rows(rows))
    serialized = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    print(serialized, end="")


if __name__ == "__main__":
    main()
