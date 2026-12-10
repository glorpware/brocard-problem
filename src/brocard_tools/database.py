"""SQLite storage for claims, their sources, dependencies, reviews and computations.

The database is the source of truth for the research (rules/mathematics.md). Every
change goes through these functions, which refuse a status the evidence doesn't back.
"""

# --- Imports --- #
import re
import sqlite3
from datetime import date
from pathlib import Path

from brocard_tools.model import (
    DATABASE_NAME,
    DUMP_NAME,
    EDITABLE_FIELDS,
    FORMAT_VERSION,
    LEAN_STATES,
    REVIEW_KINDS,
    REVIEW_OUTCOMES,
    SOURCE_KINDS,
    STATUSES,
    STATUSES_NEEDING_REASON,
    Claim,
)

# --- Configuration --- #

# -- Identifiers -- #
# A top-level branch is a capital letter (A); its children are A1, A2; theirs A1.1.
CLAIM_ID_PATTERN = re.compile(r"[A-Z](\d+(\.\d+)*)?")


# -- Schema -- #
################################################################
def _quoted_list(values: tuple[str, ...]) -> str:
    """Return the values as a quoted SQL list for a CHECK constraint."""
    return ", ".join(f"'{value}'" for value in values)


SCHEMA = f"""
CREATE TABLE meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE claims (
    id TEXT PRIMARY KEY,
    position INTEGER NOT NULL,
    title TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ({_quoted_list(STATUSES)})),
    statement TEXT NOT NULL DEFAULT '',
    branch TEXT,
    lean_file TEXT,
    lean_decl TEXT,
    lean_state TEXT CHECK (lean_state IN ({_quoted_list(LEAN_STATES)})),
    reason TEXT
);

CREATE TABLE sources (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ({_quoted_list(SOURCE_KINDS)})),
    citation TEXT NOT NULL,
    locator TEXT NOT NULL DEFAULT '',
    opened INTEGER NOT NULL DEFAULT 0 CHECK (opened IN (0, 1))
);

CREATE TABLE dependencies (
    claim_id TEXT NOT NULL REFERENCES claims (id),
    depends_on TEXT NOT NULL REFERENCES claims (id),
    PRIMARY KEY (claim_id, depends_on)
);

CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ({_quoted_list(REVIEW_KINDS)})),
    outcome TEXT NOT NULL CHECK (outcome IN ({_quoted_list(REVIEW_OUTCOMES)})),
    reviewer TEXT NOT NULL,
    reviewed_on TEXT NOT NULL,
    note TEXT NOT NULL DEFAULT ''
);

CREATE TABLE computations (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    range_checked TEXT NOT NULL,
    method_a TEXT NOT NULL,
    method_b TEXT NOT NULL,
    results TEXT NOT NULL DEFAULT '',
    computed_on TEXT NOT NULL
);
"""


# --- Types --- #


################################################################
class ClaimsError(Exception):
    """A change to the claims database was refused, with the reason."""


# --- Identifiers --- #


################################################################
def validate_claim_id(claim_id: str) -> None:
    """Raise ClaimsError unless the ID has the form A, A1 or A1.2."""
    if CLAIM_ID_PATTERN.fullmatch(claim_id) is None:
        raise ClaimsError(f"bad claim ID {claim_id!r}: use the form A, A1 or A1.2")


################################################################
def parent_of(claim_id: str) -> str | None:
    """Return the parent's ID, or None for a top-level branch."""
    if "." in claim_id:
        return claim_id.rsplit(".", 1)[0]
    if len(claim_id) > 1:
        return claim_id[0]
    return None


################################################################
def sort_key(claim_id: str) -> tuple[str, tuple[int, ...]]:
    """Return a key that sorts IDs as a tree: A, A1, A1.2, A2, B."""
    numbers = tuple(int(part) for part in re.findall(r"\d+", claim_id))
    return claim_id[0], numbers


# --- Connection --- #


################################################################
def dump_text(connection: sqlite3.Connection) -> str:
    """Return the database as SQL text: the same input always gives the same text."""
    return "\n".join(connection.iterdump()) + "\n"


################################################################
def write_dump(connection: sqlite3.Connection, repo: Path) -> None:
    """Write claims.sql, the committed source of truth, from the working database."""
    (repo / DUMP_NAME).write_text(dump_text(connection), encoding="utf-8")


################################################################
def load_dump(repo: Path) -> sqlite3.Connection:
    """Return an in-memory database built from claims.sql, without touching any file."""
    path = repo / DUMP_NAME
    if not path.is_file():
        raise ClaimsError(f"{DUMP_NAME} is missing; run `claims init`")
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript(path.read_text(encoding="utf-8"))
    connection.execute("PRAGMA foreign_keys = ON")
    row = connection.execute(
        "SELECT value FROM meta WHERE key = 'format_version'"
    ).fetchone()
    found = None if row is None else str(row["value"])
    if found != str(FORMAT_VERSION):
        connection.close()
        raise ClaimsError(
            f"{DUMP_NAME} has format version {found}, this tool reads {FORMAT_VERSION}"
        )
    return connection


################################################################
def create_database(repo: Path) -> None:
    """Create an empty working database and its dump; never overwrite either."""
    path = repo / DATABASE_NAME
    for existing in (path, repo / DUMP_NAME):
        if existing.exists():
            raise ClaimsError(f"{existing} already exists")
    connection = sqlite3.connect(path)
    try:
        with connection:
            connection.executescript(SCHEMA)
            connection.execute(
                "INSERT INTO meta (key, value) VALUES ('format_version', ?)",
                (str(FORMAT_VERSION),),
            )
        write_dump(connection, repo)
    finally:
        connection.close()


################################################################
def connect(repo: Path) -> sqlite3.Connection:
    """Open the working database, which must match the committed dump."""
    path = repo / DATABASE_NAME
    if not path.exists():
        raise ClaimsError(
            f"{path} does not exist; run `python3 scripts/restore_db.py` to build it"
            f" from {DUMP_NAME}"
        )
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    row = connection.execute(
        "SELECT value FROM meta WHERE key = 'format_version'"
    ).fetchone()
    found = None if row is None else str(row["value"])
    if found != str(FORMAT_VERSION):
        connection.close()
        raise ClaimsError(
            f"{path} has format version {found}, this tool reads {FORMAT_VERSION}"
        )
    return connection


# --- Reading --- #


################################################################
def _claim_from_row(row: sqlite3.Row) -> Claim:
    """Convert a claims row into a Claim."""
    return Claim(
        claim_id=str(row["id"]),
        position=int(row["position"]),
        title=str(row["title"]),
        status=str(row["status"]),
        statement=str(row["statement"]),
        branch=None if row["branch"] is None else str(row["branch"]),
        lean_file=None if row["lean_file"] is None else str(row["lean_file"]),
        lean_decl=None if row["lean_decl"] is None else str(row["lean_decl"]),
        lean_state=None if row["lean_state"] is None else str(row["lean_state"]),
        reason=None if row["reason"] is None else str(row["reason"]),
    )


################################################################
def get_claim(connection: sqlite3.Connection, claim_id: str) -> Claim:
    """Return the claim, or raise ClaimsError if it does not exist."""
    row = connection.execute(
        "SELECT * FROM claims WHERE id = ?", (claim_id,)
    ).fetchone()
    if row is None:
        raise ClaimsError(f"no claim {claim_id}")
    return _claim_from_row(row)


################################################################
def list_claims(
    connection: sqlite3.Connection,
    status: str | None = None,
    branch: str | None = None,
) -> list[Claim]:
    """Return claims in tree order, optionally only one status or one branch letter."""
    rows = connection.execute("SELECT * FROM claims").fetchall()
    claims = [_claim_from_row(row) for row in rows]
    if status is not None:
        claims = [claim for claim in claims if claim.status == status]
    if branch is not None:
        claims = [claim for claim in claims if claim.claim_id[0] == branch]
    return sorted(claims, key=lambda claim: sort_key(claim.claim_id))


################################################################
def children_of(connection: sqlite3.Connection, claim_id: str | None) -> list[Claim]:
    """Return the direct children of a claim (None for the top level), in order."""
    siblings = [
        claim
        for claim in list_claims(connection)
        if parent_of(claim.claim_id) == claim_id
    ]
    return sorted(siblings, key=lambda claim: claim.position)


# --- Status rules --- #


################################################################
def unmet_requirements(connection: sqlite3.Connection, claim: Claim) -> list[str]:
    """Return what the claim's status needs but the database does not record.

    This is rules/mathematics.md in code: a status is only stored when its evidence is.
    """
    problems: list[str] = []
    claim_id = claim.claim_id
    if claim.status == "formalized":
        if claim.lean_file is None or claim.lean_decl is None:
            problems.append("formalized needs a Lean file and declaration")
        elif claim.lean_state != "built":
            problems.append("formalized needs a clean build (`claims lean-verify`)")
    elif claim.status == "published":
        opened = connection.execute(
            "SELECT COUNT(*) FROM sources WHERE claim_id = ? AND kind = 'paper'"
            " AND opened = 1 AND locator != ''",
            (claim_id,),
        ).fetchone()[0]
        if opened == 0:
            problems.append(
                "published needs a paper source with a theorem or section number"
                " that was opened and read"
            )
    elif claim.status == "derived":
        passed = connection.execute(
            "SELECT COUNT(*) FROM reviews WHERE claim_id = ?"
            " AND kind = 'hostile-referee' AND outcome = 'passed'",
            (claim_id,),
        ).fetchone()[0]
        if passed == 0:
            problems.append("derived needs a passed hostile-referee review")
    elif claim.status == "computed":
        two_methods = connection.execute(
            "SELECT COUNT(*) FROM computations WHERE claim_id = ?"
            " AND range_checked != '' AND method_a != '' AND method_b != ''"
            " AND method_a != method_b",
            (claim_id,),
        ).fetchone()[0]
        if two_methods == 0:
            problems.append(
                "computed needs a stated range and two different methods that agree"
            )
    if claim.status in STATUSES_NEEDING_REASON and not (claim.reason or "").strip():
        problems.append(f"{claim.status} needs a reason")
    return problems


################################################################
def require_valid(connection: sqlite3.Connection, claim_id: str) -> None:
    """Raise ClaimsError if the stored claim's status lacks its evidence."""
    problems = unmet_requirements(connection, get_claim(connection, claim_id))
    if problems:
        raise ClaimsError(f"{claim_id}: " + "; ".join(problems))


# --- Writing --- #


################################################################
def add_claim(
    connection: sqlite3.Connection,
    claim_id: str,
    title: str,
    status: str = "heuristic",
    statement: str = "",
    branch: str | None = None,
    reason: str | None = None,
) -> None:
    """Add a claim under its parent; the ID is never changed or reused."""
    validate_claim_id(claim_id)
    parent = parent_of(claim_id)
    if parent is not None:
        get_claim(connection, parent)
    with connection:
        exists = connection.execute(
            "SELECT 1 FROM claims WHERE id = ?", (claim_id,)
        ).fetchone()
        if exists is not None:
            raise ClaimsError(f"claim {claim_id} already exists; IDs are never reused")
        position = len(children_of(connection, parent)) + 1
        connection.execute(
            "INSERT INTO claims (id, position, title, status, statement, branch,"
            " reason) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (claim_id, position, title, status, statement, branch, reason),
        )
        require_valid(connection, claim_id)


################################################################
def edit_claim(
    connection: sqlite3.Connection, claim_id: str, changes: dict[str, str | None]
) -> None:
    """Change title, statement, branch, Lean location or reason of a claim."""
    unknown = sorted(set(changes) - set(EDITABLE_FIELDS))
    if unknown:
        raise ClaimsError(f"cannot edit {', '.join(unknown)}")
    get_claim(connection, claim_id)
    with connection:
        for field, value in changes.items():
            # The field name comes from EDITABLE_FIELDS (checked above), never from
            # the caller's text, so building the statement is safe.
            connection.execute(
                f"UPDATE claims SET {field} = ? WHERE id = ?", (value, claim_id)
            )
        if "lean_file" in changes or "lean_decl" in changes:
            # A moved or renamed declaration has to be built again.
            claim = get_claim(connection, claim_id)
            state = "draft" if claim.lean_file and claim.lean_decl else None
            connection.execute(
                "UPDATE claims SET lean_state = ? WHERE id = ?", (state, claim_id)
            )
        require_valid(connection, claim_id)


################################################################
def set_status(connection: sqlite3.Connection, claim_id: str, status: str) -> None:
    """Change a claim's status, refusing one the recorded evidence doesn't support."""
    if status not in STATUSES:
        raise ClaimsError(
            f"unknown status {status!r}; use one of {', '.join(STATUSES)}"
        )
    get_claim(connection, claim_id)
    with connection:
        connection.execute(
            "UPDATE claims SET status = ? WHERE id = ?", (status, claim_id)
        )
        require_valid(connection, claim_id)


################################################################
def set_lean_state(connection: sqlite3.Connection, claim_id: str, state: str) -> None:
    """Record whether the claim's declaration was built cleanly (draft or built)."""
    claim = get_claim(connection, claim_id)
    if claim.lean_file is None or claim.lean_decl is None:
        raise ClaimsError(f"{claim_id} has no Lean declaration")
    if state not in LEAN_STATES:
        raise ClaimsError(f"unknown Lean state {state!r}")
    with connection:
        connection.execute(
            "UPDATE claims SET lean_state = ? WHERE id = ?", (state, claim_id)
        )
        # A claim that is `formalized` loses the status when its build stops passing.
        if state == "draft" and claim.status == "formalized":
            raise ClaimsError(
                f"{claim_id} is formalized but its build no longer passes;"
                " change its status first"
            )


################################################################
def record_failed_lean_audit(
    connection: sqlite3.Connection, claim_id: str, reason: str
) -> None:
    """Revoke a build rejected by a completed audit, including any formalized status."""
    claim = get_claim(connection, claim_id)
    with connection:
        if claim.status == "formalized":
            connection.execute(
                "UPDATE claims SET status = 'heuristic', lean_state = 'draft',"
                " reason = ? WHERE id = ?",
                (f"Lean audit: {reason}", claim_id),
            )
        else:
            connection.execute(
                "UPDATE claims SET lean_state = 'draft' WHERE id = ?", (claim_id,)
            )


################################################################
def add_source(
    connection: sqlite3.Connection,
    claim_id: str,
    kind: str,
    citation: str,
    locator: str = "",
    opened: bool = False,
) -> int:
    """Record where a claim comes from; return the source's number."""
    get_claim(connection, claim_id)
    if kind not in SOURCE_KINDS:
        raise ClaimsError(
            f"unknown source kind {kind!r}; use {', '.join(SOURCE_KINDS)}"
        )
    with connection:
        cursor = connection.execute(
            "INSERT INTO sources (claim_id, kind, citation, locator, opened)"
            " VALUES (?, ?, ?, ?, ?)",
            (claim_id, kind, citation, locator, 1 if opened else 0),
        )
    return int(cursor.lastrowid or 0)


################################################################
def remove_source(connection: sqlite3.Connection, source_id: int) -> None:
    """Remove a source that was recorded by mistake, keeping statuses valid."""
    row = connection.execute(
        "SELECT claim_id FROM sources WHERE id = ?", (source_id,)
    ).fetchone()
    if row is None:
        raise ClaimsError(f"no source {source_id}")
    with connection:
        connection.execute("DELETE FROM sources WHERE id = ?", (source_id,))
        require_valid(connection, str(row["claim_id"]))


################################################################
def add_dependency(
    connection: sqlite3.Connection, claim_id: str, depends_on: str
) -> None:
    """Record that a claim builds on another one."""
    get_claim(connection, claim_id)
    get_claim(connection, depends_on)
    if claim_id == depends_on:
        raise ClaimsError("a claim cannot depend on itself")
    with connection:
        connection.execute(
            "INSERT OR IGNORE INTO dependencies (claim_id, depends_on) VALUES (?, ?)",
            (claim_id, depends_on),
        )


################################################################
def remove_dependency(
    connection: sqlite3.Connection, claim_id: str, depends_on: str
) -> None:
    """Remove a dependency that was recorded by mistake or no longer holds."""
    with connection:
        cursor = connection.execute(
            "DELETE FROM dependencies WHERE claim_id = ? AND depends_on = ?",
            (claim_id, depends_on),
        )
    if cursor.rowcount == 0:
        raise ClaimsError(f"{claim_id} does not depend on {depends_on}")


################################################################
def add_review(
    connection: sqlite3.Connection,
    claim_id: str,
    kind: str,
    outcome: str,
    reviewer: str,
    note: str = "",
) -> None:
    """Record a review of a claim, dated today."""
    get_claim(connection, claim_id)
    if kind not in REVIEW_KINDS or outcome not in REVIEW_OUTCOMES:
        raise ClaimsError(
            f"review kind must be one of {REVIEW_KINDS},"
            f" outcome one of {REVIEW_OUTCOMES}"
        )
    with connection:
        connection.execute(
            "INSERT INTO reviews (claim_id, kind, outcome, reviewer, reviewed_on, note)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (claim_id, kind, outcome, reviewer, date.today().isoformat(), note),
        )


################################################################
def add_computation(
    connection: sqlite3.Connection,
    claim_id: str,
    range_checked: str,
    method_a: str,
    method_b: str,
    results: str = "",
) -> None:
    """Record a finite computation and the two independent methods that agreed."""
    get_claim(connection, claim_id)
    with connection:
        connection.execute(
            "INSERT INTO computations (claim_id, range_checked, method_a, method_b,"
            " results, computed_on) VALUES (?, ?, ?, ?, ?, ?)",
            (
                claim_id,
                range_checked,
                method_a,
                method_b,
                results,
                date.today().isoformat(),
            ),
        )


################################################################
def remove_review(connection: sqlite3.Connection, review_id: int) -> None:
    """Remove a review record that is wrong or superseded, keeping statuses valid."""
    row = connection.execute(
        "SELECT claim_id FROM reviews WHERE id = ?", (review_id,)
    ).fetchone()
    if row is None:
        raise ClaimsError(f"no review {review_id}")
    with connection:
        connection.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
        require_valid(connection, str(row["claim_id"]))


################################################################
def remove_computation(connection: sqlite3.Connection, computation_id: int) -> None:
    """Remove a wrong or superseded computation record, keeping statuses valid."""
    row = connection.execute(
        "SELECT claim_id FROM computations WHERE id = ?", (computation_id,)
    ).fetchone()
    if row is None:
        raise ClaimsError(f"no computation {computation_id}")
    with connection:
        connection.execute("DELETE FROM computations WHERE id = ?", (computation_id,))
        require_valid(connection, str(row["claim_id"]))


# --- Detail queries --- #


################################################################
def dependencies_of(connection: sqlite3.Connection, claim_id: str) -> list[str]:
    """Return the IDs a claim depends on, in tree order."""
    rows = connection.execute(
        "SELECT depends_on FROM dependencies WHERE claim_id = ?", (claim_id,)
    ).fetchall()
    return sorted((str(row["depends_on"]) for row in rows), key=sort_key)


################################################################
def sources_of(connection: sqlite3.Connection, claim_id: str) -> list[sqlite3.Row]:
    """Return a claim's source rows in the order they were recorded."""
    return connection.execute(
        "SELECT * FROM sources WHERE claim_id = ? ORDER BY id", (claim_id,)
    ).fetchall()
