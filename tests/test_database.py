"""Tests for the claims database and its status rules."""

# --- Imports --- #
import sqlite3
from pathlib import Path

import pytest

from brocard_tools.database import (
    ClaimsError,
    add_claim,
    add_computation,
    add_dependency,
    add_review,
    add_source,
    children_of,
    connect,
    create_database,
    edit_claim,
    get_claim,
    list_claims,
    parent_of,
    remove_source,
    set_lean_state,
    set_status,
    validate_claim_id,
)

# --- Identifiers --- #


################################################################
def test_parent_of_follows_the_tree() -> None:
    """A1.2 sits under A1, A1 under A, and A has no parent."""
    assert parent_of("A1.2") == "A1"
    assert parent_of("A1") == "A"
    assert parent_of("A") is None


################################################################
@pytest.mark.parametrize("bad", ["", "a1", "A.1", "A1.", "1", "AB", "A1..2"])
def test_bad_ids_are_refused(bad: str) -> None:
    """Only the forms A, A1 and A1.2 are IDs."""
    with pytest.raises(ClaimsError):
        validate_claim_id(bad)


# --- Creating and reading --- #


################################################################
def test_create_refuses_to_overwrite(repo: Path) -> None:
    """An existing database is never replaced."""
    create_database(repo)
    with pytest.raises(ClaimsError, match="already exists"):
        create_database(repo)


################################################################
def test_connect_checks_the_format_version(repo: Path) -> None:
    """A database from another format version is not read."""
    create_database(repo)
    raw = sqlite3.connect(repo / "claims.sqlite3")
    raw.execute("UPDATE meta SET value = '99' WHERE key = 'format_version'")
    raw.commit()
    raw.close()
    with pytest.raises(ClaimsError, match="format version"):
        connect(repo)


################################################################
def test_children_keep_their_order(connection: sqlite3.Connection) -> None:
    """Siblings are numbered in the order they were added."""
    add_claim(connection, "A2", "Second", 1)
    assert [c.claim_id for c in children_of(connection, "A")] == ["A1", "A2"]
    assert [c.claim_id for c in children_of(connection, None)] == ["A", "B"]


################################################################
def test_ids_are_never_reused(connection: sqlite3.Connection) -> None:
    """Adding an existing ID fails, and a missing parent fails."""
    with pytest.raises(ClaimsError, match="never reused"):
        add_claim(connection, "A1", "Again", 2)
    with pytest.raises(ClaimsError, match="no claim"):
        add_claim(connection, "C1", "Orphan", 2)


################################################################
def test_list_sorts_as_a_tree(connection: sqlite3.Connection) -> None:
    """A10 comes after A9, not after A1."""
    for number in range(2, 11):
        add_claim(connection, f"A{number}", f"Claim {number}", 1)
    ids = [claim.claim_id for claim in list_claims(connection, branch="A")]
    assert ids[:3] == ["A", "A1", "A2"]
    assert ids[-1] == "A10"


# --- Status rules --- #


################################################################
def test_new_claims_cannot_start_above_heuristic(
    connection: sqlite3.Connection,
) -> None:
    """Without evidence a claim cannot be added as derived, published or computed."""
    for status in ("derived", "published", "computed", "formalized"):
        with pytest.raises(ClaimsError):
            add_claim(connection, "C", "Claim", 1, status=status)
    assert [c.claim_id for c in list_claims(connection, branch="C")] == []


################################################################
def test_refuted_needs_a_reason(connection: sqlite3.Connection) -> None:
    """A refuted or blocked claim records why."""
    with pytest.raises(ClaimsError, match="needs a reason"):
        set_status(connection, "A1", "refuted")
    edit_claim(connection, "A1", {"reason": "counterexample at n = 7"})
    set_status(connection, "A1", "refuted")
    assert get_claim(connection, "A1").status == "refuted"


################################################################
def test_computed_needs_two_different_methods(connection: sqlite3.Connection) -> None:
    """One method, or the same method twice, is not enough."""
    with pytest.raises(ClaimsError, match="two different methods"):
        set_status(connection, "A1", "computed")
    add_computation(connection, "A1", "n up to 500", "sieve.py", "sieve.py")
    with pytest.raises(ClaimsError):
        set_status(connection, "A1", "computed")
    add_computation(connection, "A1", "n up to 500", "sieve.py", "isqrt.py")
    set_status(connection, "A1", "computed")
    assert get_claim(connection, "A1").status == "computed"


################################################################
def test_published_needs_a_source_that_was_read(connection: sqlite3.Connection) -> None:
    """A paper with a locator that was opened supports `published`; a lead does not."""
    add_source(connection, "A1", "paper", "Overholt 1993", "Thm 1")
    with pytest.raises(ClaimsError, match="opened and read"):
        set_status(connection, "A1", "published")
    number = add_source(
        connection, "A1", "paper", "Overholt 1993", "Thm 1", opened=True
    )
    set_status(connection, "A1", "published")
    with pytest.raises(ClaimsError):
        remove_source(connection, number)
    assert get_claim(connection, "A1").status == "published"


################################################################
def test_published_is_not_supported_by_the_conversation(
    connection: sqlite3.Connection,
) -> None:
    """A source of kind `conversation` never counts, even when read."""
    add_source(connection, "A1", "conversation", "response 1", "Section 3", opened=True)
    with pytest.raises(ClaimsError):
        set_status(connection, "A1", "published")


################################################################
def test_derived_needs_a_passed_referee_review(connection: sqlite3.Connection) -> None:
    """A failed review does not count; a passed one does."""
    add_review(connection, "A1", "hostile-referee", "failed", "fresh agent")
    with pytest.raises(ClaimsError, match="hostile-referee"):
        set_status(connection, "A1", "derived")
    add_review(connection, "A1", "hostile-referee", "passed", "fresh agent")
    set_status(connection, "A1", "derived")


################################################################
def test_formalized_needs_a_clean_build(connection: sqlite3.Connection) -> None:
    """Formalized needs a Lean declaration whose build passed."""
    with pytest.raises(ClaimsError, match="Lean file"):
        set_status(connection, "A1", "formalized")
    edit_claim(
        connection,
        "A1",
        {"lean_file": "Brocard/Arithmetic/X.lean", "lean_decl": "Brocard.x"},
    )
    assert get_claim(connection, "A1").lean_state == "draft"
    with pytest.raises(ClaimsError, match="clean build"):
        set_status(connection, "A1", "formalized")
    set_lean_state(connection, "A1", "built")
    set_status(connection, "A1", "formalized")
    with pytest.raises(ClaimsError):
        set_lean_state(connection, "A1", "draft")
    with pytest.raises(ClaimsError):
        edit_claim(connection, "A1", {"lean_decl": "Brocard.y"})
    assert get_claim(connection, "A1").lean_decl == "Brocard.x"


# --- Other writes --- #


################################################################
def test_failed_changes_leave_the_database_unchanged(
    connection: sqlite3.Connection,
) -> None:
    """A refused status change is rolled back."""
    with pytest.raises(ClaimsError):
        set_status(connection, "A1", "derived")
    assert get_claim(connection, "A1").status == "heuristic"


################################################################
def test_dependencies_refuse_self_and_unknown(connection: sqlite3.Connection) -> None:
    """A claim cannot depend on itself or on a claim that does not exist."""
    with pytest.raises(ClaimsError):
        add_dependency(connection, "A1", "A1")
    with pytest.raises(ClaimsError, match="no claim"):
        add_dependency(connection, "A1", "Z")
    add_dependency(connection, "A1", "B")
    add_dependency(connection, "A1", "B")


################################################################
def test_edit_refuses_unknown_fields(connection: sqlite3.Connection) -> None:
    """Only the documented fields can be edited, so status cannot bypass the rules."""
    with pytest.raises(ClaimsError, match="cannot edit"):
        edit_claim(connection, "A1", {"status": "derived"})


################################################################
def test_unknown_source_kind_is_refused(connection: sqlite3.Connection) -> None:
    """Source kinds come from a fixed list."""
    with pytest.raises(ClaimsError, match="unknown source kind"):
        add_source(connection, "A1", "rumor", "someone")
