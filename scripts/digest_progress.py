"""Report the progress of the paper digests in docs/reference/papers/.

Each paper has its own folder with digest.md, whose first line is the progress line
"L133 | pp 1-8 of 8 | done", and credit.toml with its status. Nothing is written:
the overview is computed, so agents working on different papers never edit one file.

Usage: python3 scripts/digest_progress.py [PAPERS_DIR]
"""

# --- Imports --- #
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

# --- Configuration --- #

PAPERS = Path(__file__).resolve().parents[1] / "docs" / "reference" / "papers"
PROGRESS = re.compile(r"^(L\d{3}) \| pp ([\d, -]+) of (\d+) \| (done|partial)\s*$")


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Progress:
    """One paper's digest progress."""

    folder: str
    key: str
    pages_done: int
    pages_total: int
    state: str
    status: str
    problem: str = ""


# --- Helpers --- #


################################################################
def count_pages(ranges: str) -> int:
    """Count the pages in a list such as "1-8, 12-14"."""
    total = 0
    for part in ranges.split(","):
        first, _, last = part.strip().partition("-")
        total += int(last or first) - int(first) + 1
    return total


################################################################
def read_folder(folder: Path) -> Progress:
    """Read one paper folder; report what is missing or malformed."""
    status = ""
    credit = folder / "credit.toml"
    if credit.is_file():
        status = str(
            tomllib.loads(credit.read_text(encoding="utf-8")).get("status", "")
        )
    digest = folder / "digest.md"
    if not digest.is_file():
        return Progress(folder.name, "", 0, 0, "", status, "no digest.md")
    first = digest.read_text(encoding="utf-8").split("\n", 1)[0]
    match = PROGRESS.match(first)
    if match is None:
        return Progress(folder.name, "", 0, 0, "", status, "bad progress line")
    key, ranges, total, state = match.groups()
    problem = "" if credit.is_file() else "no credit.toml"
    if not folder.name.startswith(key):
        problem = f"key {key} does not match the folder"
    return Progress(
        folder.name, key, count_pages(ranges), int(total), state, status, problem
    )


# --- Entry point --- #


################################################################
def main() -> int:
    """Print one line per paper and a total; exit 1 if a folder is malformed."""
    papers = Path(sys.argv[1]) if len(sys.argv) > 1 else PAPERS
    rows = [read_folder(f) for f in sorted(papers.iterdir()) if f.is_dir()]
    for row in rows:
        share = f"{row.pages_done}/{row.pages_total}" if row.pages_total else "-"
        print(f"{row.folder:32} {share:>9} {row.state:8} {row.status:12} {row.problem}")
    done = sum(r.pages_done for r in rows)
    total = sum(r.pages_total for r in rows)
    finished = sum(r.state == "done" for r in rows)
    print(f"{len(rows)} papers, {finished} done; {done}/{total} pages")
    return 1 if any(r.problem for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
