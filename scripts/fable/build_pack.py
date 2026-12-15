"""Build docs/fable/PACK.md, the dense context file sent to the Fable API sessions.

The pack is the hand-written header (docs/fable/header.md) followed by sections built
from the claims database, the literature index and the parking lot. Run from the
repository root using the committed claims.sql:

    python3 scripts/fable/build_pack.py [--check]

With --check it only reports whether PACK.md is up to date.
"""

# --- Imports --- #
import argparse
import re
import sqlite3
import sys
from pathlib import Path

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[2]
HEADER = ROOT / "docs" / "fable" / "header.md"
PACK = ROOT / "docs" / "fable" / "PACK.md"
DUMP = ROOT / "claims.sql"
LITERATURE = ROOT / "docs" / "reference" / "literature.md"
PARKING = ROOT / "parking-lot.md"


STATUS = {
    "formalized": "F",
    "published": "P",
    "derived": "D",
    "computed": "C",
    "heuristic": "h",
    "conjecture": "?",
    "refuted": "X",
    "blocked": "B",
}

# Plain-text compressions that keep the meaning. Applied to generated lines only.
SUBSTITUTIONS = [
    (r"\bfor all sufficiently large\b", "for all large"),
    (r"\bsufficiently large\b", "large"),
    (r"\bif and only if\b", "iff"),
    (r"\bpositive integers?\b", "pos. int."),
    (r"\bthe conversation\b", "conv."),
    (r"\bnot yet\b", "not"),
    (r"<=", "≤"),
    (r">=", "≥"),
    (r"\\\|", "|"),
    (r"\$", ""),
    (r"\s+", " "),
]

# Branch order in the pack: the problem first, the obstacles last.
FIRST, LAST = "P", "G"

# Parking-lot entries about Lean, tooling or approvals; not research leads.
PARKING_SKIP = {"H18", "H19", "K42", "K48", "K59", "K71", "K72", "K73"}

# A statement shorter than this gets its title in front, for context.
SHORT_STATEMENT = 70


# --- Rendering --- #


################################################################
def natural_key(claim_id: str) -> tuple[str, tuple[int, ...]]:
    """Sort A10.2 after A9.1 and A1.10 after A1.9; P first and G last."""
    head = re.match(r"[A-Z]+", claim_id)
    prefix = head.group(0) if head else ""
    numbers = tuple(int(part) for part in re.findall(r"\d+", claim_id[len(prefix) :]))
    rank = {FIRST: "0", LAST: "~"}.get(prefix, prefix)
    return rank, numbers


################################################################
def squeeze(text: str) -> str:
    """Apply the compressions and trim."""
    for pattern, replacement in SUBSTITUTIONS:
        text = re.sub(pattern, replacement, text)
    return text.strip().rstrip(".")


################################################################
def claims_section(db: sqlite3.Connection) -> list[str]:
    """One line per claim, grouped by branch, in tree order."""
    computed: dict[str, list[str]] = {}
    for claim_id, checked in db.execute(
        "SELECT claim_id, range_checked FROM computations ORDER BY id"
    ):
        ranges = computed.setdefault(claim_id, [])
        if squeeze(checked) not in ranges:
            ranges.append(squeeze(checked))
    rows = list(
        db.execute(
            "SELECT id, status, title, statement, reason, lean_state FROM claims"
        )
    )
    rows.sort(key=lambda row: natural_key(row[0]))
    # Fix: the last filename in a branch can describe just one subproblem.
    titles = {row[0]: row[2] for row in rows if len(row[0]) == 1}
    edges: dict[str, list[str]] = {}
    for owner, target in db.execute(
        "SELECT claim_id, depends_on FROM dependencies ORDER BY claim_id, depends_on"
    ):
        edges.setdefault(owner, []).append(target)
    lines: list[str] = []
    current = ""
    for claim_id, status, title, statement, reason, lean_state in rows:
        branch = re.match(r"[A-Z]+", claim_id)
        letter = branch.group(0) if branch else "?"
        if letter != current:
            current = letter
            lines.append(f"\n## {letter} {titles.get(letter, '')}".rstrip())
        # Fix: claims link from branches/, but the pack lives under docs/fable/.
        text = squeeze(statement).replace("](../docs/research/", "](../research/")
        if len(text) < SHORT_STATEMENT and squeeze(title).lower() not in text.lower():
            text = f"{squeeze(title)}: {text}" if text else squeeze(title)
        line = f"{claim_id} {STATUS[status]} {text}"
        if claim_id in edges:
            line += " ←" + ",".join(edges[claim_id])
        if claim_id in computed:
            line += " [checked " + "; ".join(computed[claim_id]) + "]"
        if reason:
            line += " ⊥ " + squeeze(reason)
        if lean_state == "draft":
            line += " [Lean draft]"
        lines.append(line)
    return lines


################################################################
def literature_section() -> list[str]:
    """Literature keys with author, year and title; links removed."""
    lines = ["\n## Literature (key: ref). * = statement read here; others are leads"]
    read = {"L11", "L18", "L30", "L47", "L50", "L86", "L95", "L120", "L145", "L147"}
    for raw in LITERATURE.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\| (L\d+) \| (.+) \|$", raw)
        if not match:
            continue
        key, ref = match.groups()
        ref = re.sub(r"\[[^\]]*\]\([^)]*\)", "", ref)
        ref = re.sub(r"https?://\S+", "", ref)
        ref = re.sub(r"[:,]?\s+and\s*$", "", squeeze(ref)).rstrip(" ,.")
        mark = "*" if key in read else ""
        lines.append(f"{key}{mark} {ref}")
    lines += [
        "L150* Browkin 2008, A weak effective abc-conjecture, Funct. Approx. 39 (exact"
        " Brocard classification under abc(1.8))",
        "L151* Cushing, Pascoe 2016, Powerful numbers and the ABC-conjecture, arXiv",
        "L152* Dusart 2018, Explicit estimates of some functions over primes,"
        " Ramanujan J. 45",
        "L153* Maynard 2013, On the Brun-Titchmarsh theorem, Acta Arith. 157",
    ]
    return lines


################################################################
def parking_section() -> list[str]:
    """Parking-lot entries: ID, entry and why it might matter."""
    lines = ["\n## Parking lot (ID entry — why)"]
    for raw in PARKING.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\| ([HK]\d+) \| (.+?) \| (.+?) \| (.+?) \|$", raw)
        if match and match.group(1) not in PARKING_SKIP:
            key, entry, _source, why = match.groups()
            # Fix: the parking lot is at the repository root, two levels above PACK.
            line = f"{key} {squeeze(entry)} — {squeeze(why)}"
            lines.append(line.replace("](branches/", "](../../branches/"))
    return lines


################################################################
def build() -> str:
    """Return the full pack text."""
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(DUMP.read_text(encoding="utf-8"))
        body = claims_section(db)
    finally:
        db.close()
    parts = [HEADER.read_text(encoding="utf-8").rstrip()]
    parts.append(
        "\n# CLAIMS (ID status text). F formalized(Lean) P published(read) D derived"
        "(refereed proof) C computed(2 methods, range) h heuristic ? conjecture"
        " X refuted B blocked; ⊥ = obstruction"
    )
    parts += body + literature_section() + parking_section()
    return "\n".join(parts) + "\n"


# --- Entry point --- #


################################################################
def main() -> int:
    """Write the pack, or with --check compare it with the file on disk."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="only report staleness")
    args = parser.parse_args()
    text = build()
    if args.check:
        current = PACK.read_text(encoding="utf-8") if PACK.exists() else ""
        if current != text:
            print("docs/fable/PACK.md is out of date", file=sys.stderr)
            return 1
        return 0
    PACK.write_text(text, encoding="utf-8")
    size = len(text.encode("utf-8"))
    print(f"wrote {PACK.relative_to(ROOT)}: {size} bytes, ~{size // 4} tokens (rough)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
