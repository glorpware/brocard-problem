"""Tests for the generated files and the project check."""

# --- Imports --- #
import sqlite3
from pathlib import Path

import pytest

from brocard_tools.check import run_checks
from brocard_tools.database import (
    add_claim,
    edit_claim,
    list_claims,
    set_lean_state,
    set_status,
    write_dump,
)
from brocard_tools.render import (
    module_name,
    render_index,
    render_lean_audit,
    render_lean_root,
    render_node_digest,
)

# --- Helpers --- #


################################################################
def write(repo: Path, relative: str, text: str) -> None:
    """Write a file under the repository, creating folders."""
    path = repo / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


################################################################
def write_consistent_files(repo: Path, connection: sqlite3.Connection) -> None:
    """Write the generated files and digests that a clean repository has."""
    write(repo, "INDEX.md", render_index(connection))
    for claim in list_claims(connection):
        write(repo, f"ai/{claim.claim_id}.md", render_node_digest(connection, claim))
    write(repo, "branches/A-arithmetic.md", "# A\n")
    write(
        repo,
        "ai/DIGEST.md",
        "A [heuristic] arithmetic\nA1 [heuristic] consecutive\nB [heuristic] modular\n",
    )


################################################################
def run(
    repo: Path, capsys: pytest.CaptureFixture[str], connection: sqlite3.Connection
) -> tuple[int, str]:
    """Dump the database as `claims` would, run the project check, return the result."""
    write_dump(connection, repo)
    code = run_checks(repo)
    return code, capsys.readouterr().out


# --- Render --- #


################################################################
def test_digest_math_keeps_code_and_claim_intact(
    connection: sqlite3.Connection,
) -> None:
    """Avoid Markdown conflicts in the generated copy only."""
    original = (
        r"Use the [function $K$](../note_(a).md) and a degree-$n$ map. "
        r"The $n$th value is $$\{a_*\,b,\|v\|\}$$. "
        r"See $\mathrm{Cl}_S(K_+)$ and $\operatorname*{argmax}_x f(x)$. "
        r"Keep `$a_*$` and ``hello ` $a_*$``."
    )
    edit_claim(connection, "A", {"statement": original})
    claim = next(c for c in list_claims(connection) if c.claim_id == "A")
    result = render_node_digest(connection, claim)
    assert r"[function](../note_(a).md) $K$ and a degree $n$ map" in result
    assert r"$n$-th value is $\lbrace a_\ast\thinspace b,\Vert v\Vert\rbrace$" in result
    assert r"$\mathrm{Cl} _ S(K_+)$" in result
    assert r"$\operatorname*{argmax} _ x f(x)$" in result
    assert "Keep `$a_*$` and ``hello ` $a_*$``." in result
    assert claim.statement == original


################################################################
def test_index_lists_the_tree_with_status(connection: sqlite3.Connection) -> None:
    """The index nests children under parents and counts statuses."""
    text = render_index(connection)
    assert "| heuristic | 3 |" in text
    assert "- [**A**](branches/A-arithmetic.md) Arithmetic (`heuristic`)" in text
    assert "  - [**A1**](branches/A-arithmetic.md) Consecutive factors" in text
    assert "- **B** Modular methods" in text


################################################################
def test_index_reads_claims_once_in_sibling_order(
    connection: sqlite3.Connection,
) -> None:
    """A single read keeps position order, breaking ties by numeric ID."""
    add_claim(connection, "A10", "Tenth")
    add_claim(connection, "A2", "Second")
    add_claim(connection, "A2.1", "Nested")
    connection.execute("UPDATE claims SET position = 0 WHERE id IN ('A10', 'A2')")
    statements: list[str] = []
    connection.set_trace_callback(statements.append)
    try:
        text = render_index(connection)
    finally:
        connection.set_trace_callback(None)
    order = ["A", "A2", "A2.1", "A10", "A1", "B"]
    offsets = [text.index(f"**{claim_id}**") for claim_id in order]
    assert offsets == sorted(offsets)
    assert len([sql for sql in statements if "from claims" in sql.lower()]) == 1


################################################################
def test_lean_files_list_claim_modules(connection: sqlite3.Connection) -> None:
    """The root imports each Lean file once; the audit prints each declaration."""
    edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Arithmetic/X.lean", "lean_decl": "Brocard.x"},
    )
    assert "import Brocard.Arithmetic.X\n" in render_lean_root(connection)
    audit = render_lean_audit(connection)
    assert "import Brocard\n" in audit
    assert "#print axioms Brocard.x\n" in audit
    assert module_name("Brocard/A/B.lean") == "Brocard.A.B"


# --- Project check --- #


################################################################
def test_clean_repository_passes(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """A consistent repository has no findings."""
    write_consistent_files(repo, connection)
    code, output = run(repo, capsys, connection)
    assert code == 0, output
    assert "0 error(s), 0 warning(s)" in output


################################################################
def test_missing_dump_is_an_error(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Without claims.sql the check fails with the format the checker expects."""
    code = run_checks(repo)
    output = capsys.readouterr().out
    assert code == 1
    assert "error claims: claims.sql: claims.sql is missing" in output


################################################################
def test_working_copy_must_match_the_dump(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """A database changed behind the tool's back is reported; no database is fine."""
    write_consistent_files(repo, connection)
    code, output = run(repo, capsys, connection)
    assert code == 0, output
    connection.execute("UPDATE claims SET title = 'Changed' WHERE id = 'A1'")
    connection.commit()
    code = run_checks(repo)
    output = capsys.readouterr().out
    assert code == 1
    assert "error claims: claims.sqlite3: differs from claims.sql" in output
    (repo / "claims.sqlite3").unlink()
    # The dump is the source of truth, so a missing working copy is not a problem.
    code = run_checks(repo)
    assert code == 0, capsys.readouterr().out


################################################################
def test_stale_index_is_an_error(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """An INDEX.md that differs from the database is reported."""
    write_consistent_files(repo, connection)
    add_claim(connection, "B1", "New claim")
    code, output = run(repo, capsys, connection)
    assert code == 1
    assert "error generated: INDEX.md: out of date" in output


################################################################
def test_digest_must_match_statuses_and_caps(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """Digest lines carry each status; node digests carry theirs and stay small."""
    write_consistent_files(repo, connection)
    write(repo, "ai/A1.md", "id=A1 status=conjecture\n")
    write(repo, "ai/Z9.md", "id=Z9 status=heuristic\n")
    write(repo, "ai/B.md", "id=B status=heuristic\n" + "x" * 4000)
    code, output = run(repo, capsys, connection)
    assert code == 1
    assert "ai/A1.md: first line must start `id=A1 status=heuristic`" in output
    assert "ai/Z9.md: belongs to no claim" in output
    assert "ai/B.md: " in output
    assert "bytes, cap is 3072" in output


################################################################
def test_translation_is_required_for_lean_backed_claims(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """A Lean claim needs its section, plain statement, proof idea and Lean name."""
    edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Arithmetic/X.lean", "lean_decl": "Brocard.x"},
    )
    write_consistent_files(repo, connection)
    write(repo, "lean/Brocard.lean", render_lean_root(connection))
    write(repo, "lean/Audit.lean", render_lean_audit(connection))
    write(
        repo,
        "lean/Brocard/Arithmetic/X.lean",
        "/-! Claim A1: statement. -/\ntheorem x : True := trivial\n",
    )
    code, output = run(repo, capsys, connection)
    assert code == 1
    assert "error branches: A1: no `### A1` section in A-arithmetic.md" in output
    write(
        repo,
        "branches/A-arithmetic.md",
        "### A1 Consecutive\nPlain statement: s\nProof idea: p\nLean: `Brocard.x`\n",
    )
    code, output = run(repo, capsys, connection)
    assert code == 0, output


################################################################
def test_lean_files_must_match_claims(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """A Lean file without a claim, a missing docstring and sorry are reported."""
    edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Arithmetic/X.lean", "lean_decl": "Brocard.x"},
    )
    write_consistent_files(repo, connection)
    write(
        repo,
        "branches/A-arithmetic.md",
        "### A1\nPlain statement:\nProof idea:\nLean:\n",
    )
    write(repo, "lean/Brocard.lean", render_lean_root(connection))
    write(repo, "lean/Audit.lean", render_lean_audit(connection))
    write(repo, "lean/Brocard/Arithmetic/X.lean", "theorem x : True := by sorry\n")
    write(repo, "lean/Brocard/Stray.lean", "theorem stray : True := trivial\n")
    code, output = run(repo, capsys, connection)
    assert code == 1
    assert "lean: Brocard/Stray.lean: belongs to no claim" in output
    assert "must start with a docstring naming `Claim A1`" in output
    assert "warning lean: A1: uses sorry" in output
    set_lean_state(connection, "A1", "built")
    write_consistent_files(repo, connection)
    code, output = run(repo, capsys, connection)
    assert "error lean: A1: uses sorry" in output


################################################################
def test_status_without_evidence_is_an_error(
    repo: Path, connection: sqlite3.Connection, capsys: pytest.CaptureFixture[str]
) -> None:
    """A database edited behind the tool's back is caught by the check."""
    write_consistent_files(repo, connection)
    connection.execute("UPDATE claims SET status = 'derived' WHERE id = 'A1'")
    connection.commit()
    write(repo, "INDEX.md", render_index(connection))
    write(repo, "ai/DIGEST.md", "A [heuristic]\nA1 [derived]\nB [heuristic]\n")
    code, output = run(repo, capsys, connection)
    assert code == 1
    assert "error claims: A1: derived needs a passed hostile-referee review" in output


################################################################
def test_formalized_claim_passes_after_build(
    repo: Path, connection: sqlite3.Connection
) -> None:
    """Setting `formalized` after a build leaves the database valid."""
    edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Arithmetic/X.lean", "lean_decl": "Brocard.x"},
    )
    set_lean_state(connection, "A1", "built")
    set_status(connection, "A1", "formalized")
    assert "(`formalized`)" in render_index(connection)
