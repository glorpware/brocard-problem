"""Cross-check the compact research register against the committed claims."""

# --- Imports --- #
import re
import runpy
from contextlib import closing
from pathlib import Path

from brocard_tools.database import load_dump

# --- Paths --- #
ROOT = Path(__file__).resolve().parents[1]

# --- Tests --- #


################################################################
def test_research_pack_register() -> None:
    """Check branch names, claim coverage and every direct dependency."""
    render = runpy.run_path(str(ROOT / "scripts/fable/build_pack.py"))
    with closing(load_dump(ROOT)) as database:
        rows = render["claims_section"](database)
        expected = dict(database.execute("SELECT id,title FROM claims"))
        edges = set(
            map(tuple, database.execute("SELECT claim_id,depends_on FROM dependencies"))
        )
    seen: set[str] = set()
    links: set[tuple[str, str]] = set()
    for row in rows:
        if row.startswith("\n## "):
            continue
        claim = row.split()[0]
        assert claim not in seen
        seen.add(claim)
        if len(claim) == 1:
            assert f"\n## {claim} {expected[claim]}" in rows
        match = re.search(r" ←([A-Z][A-Z0-9.,]*)", row)
        if match:
            links.update((claim, item) for item in match[1].split(","))
    assert seen == set(expected)
    assert links == edges
    pack = render["build"]()
    assert "\n".join(rows) in pack
    assert "](branches/" not in pack


################################################################
def test_research_pack_relative_links() -> None:
    """Resolve the actual claim and parking lot links from the generated file."""
    path = ROOT / "docs/fable/PACK.md"
    render = runpy.run_path(str(ROOT / "scripts/fable/build_pack.py"))
    links = set(re.findall(r"\]\((\.\.?/[^)#\s]+\.md)(?:#[^)]*)?\)", render["build"]()))
    assert links
    assert not {link for link in links if not (path.parent / link).is_file()}
    assert "../research/2026-12-11-prime-profile.md" in links
