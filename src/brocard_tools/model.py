"""Vocabulary and plain data types shared by the claims tool."""

# --- Imports --- #
from dataclasses import dataclass

# --- Configuration --- #

# -- Database -- #
FORMAT_VERSION = 1
# The committed source of truth is the text dump; the SQLite file is a working copy
# built from it and never committed (rules/app-data.md).
DUMP_NAME = "claims.sql"
DATABASE_NAME = "claims.sqlite3"

# -- Vocabulary (rules/mathematics.md) -- #
# Seven levels; the last one is two statuses because a claim is either shown false
# or stuck. "unverified" is not a status: it is a claim that has none.
STATUSES = (
    "formalized",
    "published",
    "derived",
    "computed",
    "heuristic",
    "conjecture",
    "refuted",
    "blocked",
)
STATUSES_NEEDING_REASON = ("refuted", "blocked")
SOURCE_KINDS = ("paper", "conversation", "script", "dataset", "web")
REVIEW_KINDS = ("hostile-referee",)
REVIEW_OUTCOMES = ("passed", "failed")
LEAN_STATES = ("draft", "built")

# -- Fields that `claims edit` may change -- #
EDITABLE_FIELDS = (
    "title",
    "statement",
    "branch",
    "lean_file",
    "lean_decl",
    "reason",
)

# -- Axioms a formalized claim may depend on (rules/mathematics.md) -- #
STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Claim:
    """One row of the claims table."""

    claim_id: str
    position: int
    title: str
    status: str
    statement: str
    branch: str | None
    lean_file: str | None
    lean_decl: str | None
    lean_state: str | None
    reason: str | None
    response: int

    ############################################################
    @property
    def depth(self) -> int:
        """Return 1 for a top-level claim such as A, 2 for A1, 3 for A1.2."""
        return 1 + self.claim_id.count(".") + (1 if len(self.claim_id) > 1 else 0)
