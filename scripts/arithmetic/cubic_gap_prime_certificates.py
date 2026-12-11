"""Certify selected Wilson cubic obstructions inside the A8 finite gap.

Method A proves primality of p = 3 * 2**m + 1 using Proth's order
criterion and CPython modular exponentiation. The separate C++ verifier
uses the full Lucas criterion and GMP arithmetic. These are selected
examples, not an exhaustive search over exponents or prime values.

No factorial or full forced divisor is constructed. For these indices,
v_2(n!/4) = n - 4, so the exact integer margin n >= 24 * (m + 1)
certifies D**(m + 1) > n!/4 by the written factorial bound. Only a
nontrivial cubic character gives a forced-residue rejection at that depth.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path
from typing import TypedDict

EXPONENTS = (
    30,
    36,
    41,
    66,
    189,
    201,
    209,
    276,
    353,
    408,
    438,
    534,
    2208,
    2816,
    3168,
    3189,
    3912,
)
PASSING_CONTROLS = (41, 209)
TSV_HEADER = (
    "m\tn\tp\tproth_base\tlucas_base\ttwo_cubic_character\texcluded"
    "\trejection_depth_bound"
)


class Certificate(TypedDict):
    """One exact prime certificate and its Wilson cubic test result."""

    exponent_m: int
    n: str
    prime_p: str
    proth_base: int
    lucas_base: int
    two_cubic_character: str
    excluded_by_non_cube: bool
    even_exponent_family: bool
    exact_decision_depth: int
    forced_lift_depth_bound: int | None


def build() -> list[Certificate]:
    """Build all 17 selected certificates with exact integer operations."""
    rows: list[Certificate] = []
    for m in EXPONENTS:
        n = 3 << m
        p = n + 1
        two_part = 1 << m
        assert two_part * two_part > p
        proth_base = next(a for a in range(2, 100) if pow(a, n // 2, p) == p - 1)
        # This equality proves primality; no probable-prime routine is used.
        assert pow(proth_base, n // 2, p) == p - 1
        lucas_base = next(
            b
            for b in range(2, 100)
            if pow(b, n, p) == 1
            and all(gcd(pow(b, n // q, p) - 1, p) == 1 for q in (2, 3))
        )
        residue = pow(2, n // 3, p)
        noncube = residue != 1
        assert noncube == (m not in PASSING_CONTROLS)
        if m % 2 == 0:
            assert noncube
        assert pow(residue, 3, p) == 1
        assert n > 10**8
        # n < 2**(m+2) < exp(m+2); the logarithmic gap is checked exactly.
        assert m + 2 < 13500

        # s_2(n)=2, hence e_2(n!/4)=n-4 and e_2 is 2 modulo 3.
        assert m >= 6
        assert n.bit_count() == 2
        assert (n - 4) % 3 == 2
        depth = m + 1
        assert n >= 24 * depth
        # AM-GM and 7**6 < 2**17 imply n! < 2**(n*(m+5/6)).
        assert 7**6 < 2**17
        assert 6 * (n - 4) * depth >= n * (6 * m + 5)
        rows.append(
            {
                "exponent_m": m,
                "n": str(n),
                "prime_p": str(p),
                "proth_base": proth_base,
                "lucas_base": lucas_base,
                "two_cubic_character": str(residue),
                "excluded_by_non_cube": noncube,
                "even_exponent_family": m % 2 == 0,
                "exact_decision_depth": depth,
                "forced_lift_depth_bound": depth if noncube else None,
            }
        )
    assert len(rows) == 17
    assert sum(row["excluded_by_non_cube"] for row in rows) == 15
    assert sum(row["even_exponent_family"] for row in rows) == 11
    return rows


def write_evidence(rows: list[Certificate], output: Path, tsv: Path) -> None:
    """Write canonical JSON and an exact TSV consumed by Method B."""
    output.parent.mkdir(parents=True, exist_ok=True)
    tsv.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "schema_version": 1,
        "method": "Proth order certificate and CPython modular exponentiation",
        "coverage": "17 selected exponents; no intervening exponents searched",
        "exponents": list(EXPONENTS),
        "passing_controls": list(PASSING_CONTROLS),
        "depth_semantics": (
            "exact_decision_depth certifies D**k > n!/4; "
            "forced_lift_depth_bound is k only when the Wilson cubic test "
            "excludes, and null for passing controls"
        ),
        "counts": {"primes": 17, "exclusions": 15, "even_family": 11, "controls": 2},
        "rows": rows,
    }
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    with tsv.open("w") as stream:
        stream.write(TSV_HEADER + "\n")
        for row in rows:
            bound = row["forced_lift_depth_bound"]
            fields = (
                str(row["exponent_m"]),
                row["n"],
                row["prime_p"],
                str(row["proth_base"]),
                str(row["lucas_base"]),
                row["two_cubic_character"],
                str(int(row["excluded_by_non_cube"])),
                str(bound) if bound is not None else "-",
            )
            stream.write("\t".join(fields) + "\n")


def main() -> None:
    """Generate the selected evidence, optionally at explicit output paths."""
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=root / "docs/data/A8-cubic-gap-primes.json"
    )
    parser.add_argument(
        "--tsv", type=Path, default=root / "docs/data/A8-cubic-gap-primes.tsv"
    )
    args = parser.parse_args()
    rows = build()
    write_evidence(rows, args.output, args.tsv)
    print("certified 17 primes; 15 cubic exclusions; 11 even-exponent instances")
    print("passing controls: m=41,209; no forced-residue rejection claimed")
    print("exact decision depth: k=m+1; integer exponent margins verified for all rows")


if __name__ == "__main__":
    main()
