"""The `claims` command: change claims and generate the files built from them."""

# --- Imports --- #
import argparse
import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from brocard_tools import database
from brocard_tools.check import run_checks
from brocard_tools.database import ClaimsError
from brocard_tools.lean import default_lake, verify
from brocard_tools.model import (
    DATABASE_NAME,
    DUMP_NAME,
    EDITABLE_FIELDS,
    REVIEW_KINDS,
    REVIEW_OUTCOMES,
    SOURCE_KINDS,
    STATUSES,
)
from brocard_tools.render import (
    is_generated_digest,
    render_index,
    render_lean_audit,
    render_lean_root,
    render_node_digest,
)

# --- Configuration --- #
INDEX_NAME = "INDEX.md"
LEAN_DIR_NAME = "lean"
# Commands that change the database. Each rewrites claims.sql afterwards, so the
# committed source of truth never lags behind the working copy.
MUTATING_COMMANDS = frozenset(
    {
        "add",
        "edit",
        "status",
        "source",
        "unsource",
        "depend",
        "undepend",
        "review",
        "unreview",
        "compute",
        "uncompute",
        "lean-verify",
    }
)


# --- Argument parsing --- #


################################################################
def build_parser() -> argparse.ArgumentParser:
    """Return the parser with one sub-command per action."""
    parser = argparse.ArgumentParser(
        prog="claims", description="Claims database of the Brocard research repository."
    )
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(), help="repository root (default: cwd)"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("init", help="create an empty claims.sqlite3 and claims.sql")

    add = commands.add_parser("add", help="add a claim")
    add.add_argument("claim_id")
    add.add_argument("title")
    add.add_argument("--status", default="heuristic", choices=STATUSES)
    add.add_argument("--statement", default="")
    add.add_argument("--branch", help="branch file name in branches/")
    add.add_argument("--reason", help="required for refuted and blocked")

    edit = commands.add_parser("edit", help="change fields of a claim")
    edit.add_argument("claim_id")
    for field in EDITABLE_FIELDS:
        edit.add_argument(f"--{field.replace('_', '-')}", dest=field)

    status = commands.add_parser("status", help="change a claim's status")
    status.add_argument("claim_id")
    status.add_argument("status", choices=STATUSES)

    source = commands.add_parser("source", help="record a source of a claim")
    source.add_argument("claim_id")
    source.add_argument("kind", choices=SOURCE_KINDS)
    source.add_argument("citation")
    source.add_argument("--locator", default="", help="theorem or section number")
    source.add_argument("--opened", action="store_true", help="the source was read")

    unsource = commands.add_parser("unsource", help="remove a source by number")
    unsource.add_argument("source_id", type=int)

    depend = commands.add_parser("depend", help="record that a claim builds on another")
    depend.add_argument("claim_id")
    depend.add_argument("depends_on")

    undepend = commands.add_parser("undepend", help="remove a dependency")
    undepend.add_argument("claim_id")
    undepend.add_argument("depends_on")

    unreview = commands.add_parser("unreview", help="remove a review by number")
    unreview.add_argument("review_id", type=int)

    uncompute = commands.add_parser(
        "uncompute", help="remove a computation record by number"
    )
    uncompute.add_argument("computation_id", type=int)

    review = commands.add_parser("review", help="record a review of a claim")
    review.add_argument("claim_id")
    review.add_argument("outcome", choices=REVIEW_OUTCOMES)
    review.add_argument("--kind", default=REVIEW_KINDS[0], choices=REVIEW_KINDS)
    review.add_argument("--reviewer", required=True)
    review.add_argument("--note", default="")

    compute = commands.add_parser("compute", help="record a two-method computation")
    compute.add_argument("claim_id")
    compute.add_argument("--range", dest="range_checked", required=True)
    compute.add_argument("--method-a", required=True)
    compute.add_argument("--method-b", required=True)
    compute.add_argument("--results", default="")

    show = commands.add_parser("show", help="print a claim with its evidence")
    show.add_argument("claim_id")

    listing = commands.add_parser("list", help="list claims")
    listing.add_argument("--status", choices=STATUSES)
    listing.add_argument("--branch", help="top-level letter, such as A")

    commands.add_parser("index", help="write INDEX.md from the database")
    commands.add_parser(
        "digests", help="generate missing claim digests and refresh generated ones"
    )
    commands.add_parser(
        "lean-files", help="write lean/Brocard.lean and lean/Audit.lean"
    )

    verify_command = commands.add_parser(
        "lean-verify", help="build the Lean project, audit axioms, record build state"
    )
    verify_command.add_argument("--lake", default=default_lake())

    commands.add_parser("check", help="run the project checks")
    return parser


# --- Commands --- #


################################################################
def _print_claim(connection: sqlite3.Connection, claim_id: str) -> None:
    """Print a claim and everything recorded about it."""
    claim = database.get_claim(connection, claim_id)
    print(f"{claim.claim_id}  {claim.title}")
    print(f"status: {claim.status}")
    if claim.reason:
        print(f"reason: {claim.reason}")
    if claim.statement:
        print(f"statement: {claim.statement}")
    if claim.branch:
        print(f"branch: branches/{claim.branch}")
    if claim.lean_decl:
        print(f"lean: {claim.lean_file} :: {claim.lean_decl} ({claim.lean_state})")
    depends = database.dependencies_of(connection, claim_id)
    if depends:
        print("depends on: " + ", ".join(depends))
    for source in database.sources_of(connection, claim_id):
        read = "read" if source["opened"] else "not read"
        print(
            f"source {source['id']}: [{source['kind']}] {source['citation']}"
            f" {source['locator']} ({read})"
        )
    for row in connection.execute(
        "SELECT * FROM reviews WHERE claim_id = ?", (claim_id,)
    ):
        print(
            f"review {row['id']}: {row['kind']} {row['outcome']} by {row['reviewer']}"
            f" on {row['reviewed_on']}: {row['note']}"
        )
    for row in connection.execute(
        "SELECT * FROM computations WHERE claim_id = ?", (claim_id,)
    ):
        print(
            f"computation {row['id']} on {row['computed_on']}: {row['range_checked']}: "
            f"{row['method_a']} = {row['method_b']}: {row['results']}"
        )


################################################################
def _write_text(path: Path, text: str) -> None:
    """Write a generated file, creating its folder if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}")


################################################################
def _write_node_digests(connection: sqlite3.Connection, repo: Path) -> None:
    """Create missing nodes and atomically refresh only marked, changed nodes."""
    ai = repo / "ai"
    ai.mkdir(exist_ok=True)
    written = 0
    with TemporaryDirectory(dir=ai) as temporary:
        staged = Path(temporary) / "digest"
        for claim in database.list_claims(connection):
            database.validate_claim_id(claim.claim_id)
            path = ai / f"{claim.claim_id}.md"
            previous = path.read_text(encoding="utf-8") if path.exists() else None
            if previous is not None and not is_generated_digest(previous):
                continue
            content = render_node_digest(connection, claim)
            if content != previous:
                staged.write_text(content, encoding="utf-8")
                staged.replace(path)
                written += 1
    print(f"wrote {written} claim digest(s)")


################################################################
def _run_lean_verify(connection: sqlite3.Connection, repo: Path, lake: str) -> int:
    """Run the Lean verification and print what it found."""
    report = verify(connection, repo / LEAN_DIR_NAME, lake)
    if not report.build_ok:
        print(report.build_output)
        print("lake build failed; no claim's Lean state was changed")
        return 1
    if report.audit_error is not None:
        print(report.audit_error)
        print("Lean axiom audit failed before claim states were updated")
        return 1
    print(f"built: {len(report.built)} claim(s)")
    for claim_id, why in sorted(report.not_built.items(), key=lambda item: item[0]):
        print(f"not built: {claim_id}: {why}")
    return 1 if report.not_built else 0


################################################################
def dispatch(arguments: argparse.Namespace) -> int:
    """Run the chosen command and return its exit code."""
    repo: Path = arguments.repo
    command: str = arguments.command
    if command == "init":
        database.create_database(repo)
        print(f"created {repo / DATABASE_NAME} and {repo / DUMP_NAME}")
        return 0
    if command == "check":
        return run_checks(repo)

    if command == "digests":
        connection = database.load_dump(repo)
        try:
            _write_node_digests(connection, repo)
        finally:
            connection.close()
        return 0

    connection = database.connect(repo)
    try:
        if command == "add":
            database.add_claim(
                connection,
                arguments.claim_id,
                arguments.title,
                arguments.status,
                arguments.statement,
                arguments.branch,
                arguments.reason,
            )
        elif command == "edit":
            changes = {
                field: getattr(arguments, field)
                for field in EDITABLE_FIELDS
                if getattr(arguments, field) is not None
            }
            database.edit_claim(connection, arguments.claim_id, changes)
        elif command == "status":
            database.set_status(connection, arguments.claim_id, arguments.status)
        elif command == "source":
            number = database.add_source(
                connection,
                arguments.claim_id,
                arguments.kind,
                arguments.citation,
                arguments.locator,
                arguments.opened,
            )
            print(f"source {number}")
        elif command == "unsource":
            database.remove_source(connection, arguments.source_id)
        elif command == "depend":
            database.add_dependency(
                connection, arguments.claim_id, arguments.depends_on
            )
        elif command == "undepend":
            database.remove_dependency(
                connection, arguments.claim_id, arguments.depends_on
            )
        elif command == "unreview":
            database.remove_review(connection, arguments.review_id)
        elif command == "uncompute":
            database.remove_computation(connection, arguments.computation_id)
        elif command == "review":
            database.add_review(
                connection,
                arguments.claim_id,
                arguments.kind,
                arguments.outcome,
                arguments.reviewer,
                arguments.note,
            )
        elif command == "compute":
            database.add_computation(
                connection,
                arguments.claim_id,
                arguments.range_checked,
                arguments.method_a,
                arguments.method_b,
                arguments.results,
            )
        elif command == "show":
            _print_claim(connection, arguments.claim_id)
        elif command == "list":
            for claim in database.list_claims(
                connection, arguments.status, arguments.branch
            ):
                print(f"{claim.claim_id:<8} {claim.status:<11} {claim.title}")
        elif command == "index":
            _write_text(repo / INDEX_NAME, render_index(connection))
        elif command == "lean-files":
            lean = repo / LEAN_DIR_NAME
            _write_text(lean / "Brocard.lean", render_lean_root(connection))
            _write_text(lean / "Audit.lean", render_lean_audit(connection))
        elif command == "lean-verify":
            return _run_lean_verify(connection, repo, arguments.lake)
    finally:
        if command in MUTATING_COMMANDS:
            database.write_dump(connection, repo)
        connection.close()
    return 0


# --- Entry point --- #


################################################################
def main(argv: list[str] | None = None) -> int:
    """Parse the command line and run the command, reporting refusals clearly."""
    arguments = build_parser().parse_args(argv)
    try:
        return dispatch(arguments)
    except ClaimsError as error:
        print(f"claims: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
