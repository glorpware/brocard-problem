"""Bounded closeout diagnostic for the 11 R3.53 no-exchange cases.

This is deliberately exponential in the small number of free bits. It does
not assert an efficient replacement for the production contraction verifier.
Run from the repository root with python3 -I.
"""

# --- Imports --- #
import argparse
import json
import sys
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prefix_contraction as pc

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/data/r3-contraction-validation.json"
ARCHIVED_STALLS = {
    (26, 23),
    (31, 31),
    (32, 23),
    (32, 31),
    (38, 23),
    (40, 31),
    (41, 31),
    (45, 29),
    (48, 31),
    (56, 31),
    (65, 29),
}


# --- Helpers --- #


################################################################
def require(ok: object, message: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not ok:
        raise ValueError(message)


################################################################
def direct(forms: list[tuple[int, ...]], d: int) -> set[tuple[int, ...]]:
    """Exhaustive bit masks, determine the modular multiple from one equation."""
    found = set()
    require(forms, "diagnostic needs a nonzero signed form")
    for bits in product((0, 1), repeat=d):
        if not any(bits):
            continue
        c, *h = forms[0]
        k, rem = divmod(sum(a * b for a, b in zip(h, bits, strict=True)), -c)
        if rem:
            continue
        v = (k, *bits)
        if all(sum(a * b for a, b in zip(f, v, strict=True)) == 0 for f in forms):
            found.add(v)
    return found


################################################################
def nullspace(
    forms: list[tuple[int, ...]], d: int
) -> tuple[int, int, set[tuple[int, ...]]]:
    """Exact RREF, modular multiple first, enumerate only free bit coordinates."""
    rows = [list(map(Fraction, f)) for f in forms]
    pivots = []
    r = 0
    for col in range(d + 1):
        i = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        pivot = rows[r][col]
        rows[r] = [a / pivot for a in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                pivot = rows[i][col]
                rows[i] = [a - pivot * b for a, b in zip(rows[i], rows[r], strict=True)]
        pivots.append(col)
        r += 1
    require(pivots and pivots[0] == 0, "modular multiple not determined")
    free = [j for j in range(1, d + 1) if j not in pivots]
    found = set()
    for bits in product((0, 1), repeat=len(free)):
        v = [Fraction(0) for _ in range(d + 1)]
        for j, b in zip(free, bits, strict=True):
            v[j] = Fraction(b)
        for i, j in enumerate(pivots):
            v[j] = -sum((rows[i][column] * v[column] for column in free), Fraction(0))
        if (
            v[0].denominator != 1
            or any(b not in (0, 1) for b in v[1:])
            or not any(v[1:])
        ):
            continue
        found.add(tuple(map(int, v)))
    return len(pivots), len(free), found


################################################################
def check(row: pc.ScanRow) -> dict[str, int]:
    """Compare the two survivor searches for one stalled prefix."""
    s, t, y = row["first"], row["last"], row["prime"]
    qs = pc.blocks(s, y)
    require(qs == pc.reference_blocks(s, y), "prime block disagreement")
    M = prod(qs)
    H = pc.height(t)
    require(pc.reference_height(t) == H, "height disagreement")
    es = pc.idempotents(qs, M)
    cap = (M - 1) // (H + 1)
    require(
        cap == row["cap"] and 1 <= cap <= 3000 and 2 <= len(qs) <= 11,
        "diagnostic scope exceeded",
    )
    # Path A: enumerate all anchor-specific forms, directly test all bits.
    forms: list[tuple[int, ...]] = []
    for c in range(1, cap + 1):
        fs = pc.reference_forms(es, M, H, c)
        require(len(fs) <= 1, "not an initial contraction stall")
        forms.extend((-c, *f[1:]) for f in fs)
    # Path B: independently construct the unique sorted optimal form at c.
    opt: list[tuple[int, ...]] = []
    for c in range(1, cap + 1):
        f, edges = pc.balanced(es, M, H, c)
        require(not edges, "not an initial contraction stall")
        if f is not None:
            opt.append((-c, *f[1:]))
    require(set(forms) == set(opt), "complete form census disagreement")
    a = direct(forms, len(qs) - 1)
    rank, free, b = nullspace(opt, len(qs) - 1)
    require(a == b, "binary survivor disagreement")
    xs = [
        sum(e * bit for e, bit in zip(es[1:], v[1:], strict=True)) - v[0] * M for v in a
    ]
    require(all(x and not -H <= x <= H + 1 for x in xs), "admissible root survived")
    r = pc.least_root(qs, M)
    require(
        r == pc.reference_root(qs, M) == row["least_root"]
        and H < r <= pc.height(t + 1),
        "root boundary disagreement",
    )
    return {
        "first": s,
        "last": t,
        "prime": y,
        "blocks": len(qs),
        "cap": cap,
        "forms": len(forms),
        "rank": rank,
        "free_bits": free,
        "nonzero_binary_survivors": len(a),
        "height_admissible_survivors": 0,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Check the complete archived set of stalled prefixes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", type=Path, nargs="?", default=DEFAULT)
    args = parser.parse_args()
    rows = json.loads(args.validation.read_text(encoding="utf-8"))["scan"][
        "stalled_cases"
    ]
    # Fix: repeated valid rows could replace missing cases and still certify the census.
    keys = {(row["first"], row["prime"]) for row in rows}
    require(
        len(rows) == len(ARCHIVED_STALLS) and keys == ARCHIVED_STALLS,
        "expected the 11 distinct archived stalls",
    )
    out = [check(r) for r in rows]
    require(
        sum(r["nonzero_binary_survivors"] == 0 for r in out) == 1,
        "unexpected number of equations-only exclusions",
    )
    print(
        json.dumps(
            {
                "cases": out,
                "equations_only": 1,
                "needs_height_check": 10,
                "all_excluded": True,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
