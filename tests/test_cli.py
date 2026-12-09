"""Tests for the claims command."""

# --- Imports --- #
from pathlib import Path

import pytest

from brocard_tools.cli import main


################################################################
def claims(repo: Path, *arguments: str) -> int:
    """Run `claims --repo <repo> ...` and return the exit code."""
    return main(["--repo", str(repo), *arguments])


################################################################
def test_a_session_from_init_to_a_valid_check(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Create claims, add evidence, generate files and pass the project check."""
    assert claims(repo, "init") == 0
    assert claims(repo, "add", "A", "Arithmetic", "--branch", "A.md") == 0
    assert claims(repo, "add", "A1", "Consecutive") == 0
    assert (
        claims(repo, "source", "A1", "conversation", "AI session", "--locator", "4")
        == 0
    )
    assert claims(repo, "depend", "A1", "A") == 0
    assert claims(repo, "show", "A1") == 0
    shown = capsys.readouterr().out
    assert "status: heuristic" in shown
    assert "depends on: A" in shown
    assert claims(repo, "index") == 0
    (repo / "branches").mkdir()
    (repo / "branches" / "A.md").write_text("# A\n", encoding="utf-8")
    (repo / "ai").mkdir()
    (repo / "ai" / "DIGEST.md").write_text(
        "A [heuristic]\nA1 [heuristic]\n", encoding="utf-8"
    )
    assert claims(repo, "check") == 0


################################################################
def test_records_can_be_removed_and_the_dump_follows(repo: Path) -> None:
    """The three removal commands remove one record each and rewrite claims.sql."""
    dump = repo / "claims.sql"
    assert claims(repo, "init") == 0
    assert claims(repo, "add", "A", "Arithmetic", "--branch", "A.md") == 0
    assert claims(repo, "add", "A1", "Consecutive") == 0
    assert claims(repo, "depend", "A1", "A") == 0
    assert '"dependencies" VALUES' in dump.read_text(encoding="utf-8")
    assert claims(repo, "undepend", "A1", "A") == 0
    assert '"dependencies" VALUES' not in dump.read_text(encoding="utf-8")
    assert claims(repo, "undepend", "A1", "A") == 1
    assert claims(repo, "review", "A1", "passed", "--reviewer", "fresh agent") == 0
    assert '"reviews" VALUES(1,' in dump.read_text(encoding="utf-8")
    assert claims(repo, "status", "A1", "derived") == 0
    assert claims(repo, "unreview", "1") == 1
    assert '"reviews" VALUES(1,' in dump.read_text(encoding="utf-8")
    assert claims(repo, "status", "A1", "heuristic") == 0
    assert claims(repo, "unreview", "1") == 0
    assert '"reviews" VALUES' not in dump.read_text(encoding="utf-8")
    compute = ("compute", "A1", "--range", "n up to 500", "--method-a", "sieve.py")
    assert claims(repo, *compute, "--method-b", "isqrt.py") == 0
    assert '"computations" VALUES(1,' in dump.read_text(encoding="utf-8")
    assert claims(repo, "uncompute", "1") == 0
    assert '"computations" VALUES' not in dump.read_text(encoding="utf-8")
    assert claims(repo, "uncompute", "1") == 1


################################################################
def test_refusals_are_reported_not_raised(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A refused change prints the reason and returns 1."""
    claims(repo, "init")
    claims(repo, "add", "A", "Arithmetic")
    capsys.readouterr()
    assert claims(repo, "status", "A", "derived") == 1
    assert "hostile-referee" in capsys.readouterr().err
    assert claims(repo, "add", "A", "Again") == 1
    assert claims(repo, "show", "Z") == 1


################################################################
def test_list_filters_by_status(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`list --status` prints only claims with that status."""
    claims(repo, "init")
    claims(repo, "add", "A", "One")
    claims(repo, "add", "B", "Two", "--status", "conjecture")
    capsys.readouterr()
    assert claims(repo, "list", "--status", "conjecture") == 0
    output = capsys.readouterr().out
    assert "Two" in output
    assert "One" not in output
