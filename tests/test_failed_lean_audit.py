"""Regression coverage for incomplete axiom audits."""

# --- Imports --- #
import sqlite3
import subprocess
from pathlib import Path

import pytest

from brocard_tools import database, lean

# --- Tests --- #


################################################################
def test_failed_audit_cannot_mark_a_claim_built(
    connection: sqlite3.Connection, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A later audit error invalidates a plausible earlier declaration report."""
    database.edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Example.lean", "lean_decl": "Brocard.example"},
    )
    runs = iter(
        [
            subprocess.CompletedProcess(["lake", "build"], 0, "", ""),
            subprocess.CompletedProcess(
                ["lake", "env", "lean"],
                1,
                "'Brocard.example' does not depend on any axioms\n",
                "error: later declaration failed",
            ),
        ]
    )
    monkeypatch.setattr(lean, "_run", lambda *_: next(runs))
    result = lean.verify(connection, repo)
    assert not result.built
    assert result.build_ok
    assert result.audit_error is not None
    assert "later declaration failed" in result.audit_error
    assert database.get_claim(connection, "A1").lean_state == "draft"


################################################################
@pytest.mark.parametrize(
    "axioms", ["", "'Brocard.example' depends on axioms: [sorryAx]"]
)
def test_completed_audit_revokes_unsupported_build(
    connection: sqlite3.Connection,
    repo: Path,
    monkeypatch: pytest.MonkeyPatch,
    axioms: str,
) -> None:
    """A completed audit can invalidate an earlier successful proof."""
    database.edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Example.lean", "lean_decl": "Brocard.example"},
    )
    database.set_lean_state(connection, "A1", "built")
    database.set_status(connection, "A1", "formalized")
    runs = iter(
        [
            subprocess.CompletedProcess(["lake", "build"], 0, "", ""),
            subprocess.CompletedProcess(["lake", "env", "lean"], 0, axioms, ""),
        ]
    )
    monkeypatch.setattr(lean, "_run", lambda *_: next(runs))
    result = lean.verify(connection, repo)
    assert "A1" in result.not_built
    updated = database.get_claim(connection, "A1")
    assert updated.lean_state == "draft"
    assert updated.status == "heuristic"
