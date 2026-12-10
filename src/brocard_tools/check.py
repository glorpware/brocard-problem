"""Project check for the workspace checker (rules/projects.md, "Project checks").

Reads the repository without changing it and prints one line per finding:
`error <check>: <where>: <message>` or `warning <check>: <where>: <message>`.
"""

# --- Imports --- #
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

from brocard_tools.database import (
    ClaimsError,
    dump_text,
    list_claims,
    load_dump,
    unmet_requirements,
)
from brocard_tools.model import DATABASE_NAME, DUMP_NAME, Claim
from brocard_tools.render import (
    NODE_DIGEST_MAX_BYTES,
    is_generated_digest,
    render_index,
    render_lean_audit,
    render_lean_root,
    render_node_digest,
)

# --- Configuration --- #

# -- Files and limits (rules/mathematics.md) -- #
DIGEST_MAX_BYTES = 4096
DIGEST_MAX_DEPTH = 2
STATEMENT_LABELS = ("Plain statement:", "Proof idea:")
LEAN_LABEL = "Lean:"
STATUSES_WITH_TRANSLATION = ("formalized", "derived")
DECLARATION_KEYWORDS = "theorem|lemma|def|abbrev|instance|structure|inductive"


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Finding:
    """One problem the check found."""

    severity: str
    check: str
    where: str
    message: str

    ################################################################
    ############################################################
    def line(self) -> str:
        """Return the finding in the checker's output format."""
        return f"{self.severity} {self.check}: {self.where}: {self.message}"


# --- Claims --- #


################################################################
def check_claims(connection: sqlite3.Connection, repo: Path) -> list[Finding]:
    """Report claims whose status lacks evidence and branch files that are missing."""
    findings: list[Finding] = []
    for claim in list_claims(connection):
        for problem in unmet_requirements(connection, claim):
            findings.append(Finding("error", "claims", claim.claim_id, problem))
        if (
            claim.branch is not None
            and not (repo / "branches" / claim.branch).is_file()
        ):
            findings.append(
                Finding(
                    "error",
                    "claims",
                    claim.claim_id,
                    f"branches/{claim.branch} is missing",
                )
            )
    return findings


# --- Generated files --- #


################################################################
def _compare_generated(path: Path, expected: str, command: str) -> list[Finding]:
    """Report a generated file that is missing or differs from what it should be."""
    if not path.is_file():
        return [
            Finding("error", "generated", path.name, f"missing; run `claims {command}`")
        ]
    if path.read_text(encoding="utf-8") != expected:
        return [
            Finding(
                "error", "generated", path.name, f"out of date; run `claims {command}`"
            )
        ]
    return []


################################################################
def check_generated(connection: sqlite3.Connection, repo: Path) -> list[Finding]:
    """Report an INDEX.md or Lean root/audit file that differs from the database."""
    findings = _compare_generated(repo / "INDEX.md", render_index(connection), "index")
    if any(claim.lean_file for claim in list_claims(connection)):
        lean = repo / "lean"
        findings += _compare_generated(
            lean / "Brocard.lean", render_lean_root(connection), "lean-files"
        )
        findings += _compare_generated(
            lean / "Audit.lean", render_lean_audit(connection), "lean-files"
        )
    return findings


# --- Lean files --- #


################################################################
def _code_without_comments(text: str) -> str:
    """Return Lean source with line comments and block comments removed."""
    without_blocks = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    return re.sub(r"--[^\n]*", "", without_blocks)


################################################################
def _check_lean_claim(claim: Claim, lean: Path) -> list[Finding]:
    """Report problems with one claim's Lean file."""
    if claim.lean_file is None or claim.lean_decl is None:
        return []
    path = lean / claim.lean_file
    if not path.is_file():
        return [
            Finding("error", "lean", claim.claim_id, f"{claim.lean_file} is missing")
        ]
    findings: list[Finding] = []
    text = path.read_text(encoding="utf-8")
    last_name = claim.lean_decl.rsplit(".", 1)[-1]
    declared = re.search(
        rf"\b({DECLARATION_KEYWORDS})\s+{re.escape(last_name)}\b", text
    )
    if declared is None:
        findings.append(
            Finding(
                "error",
                "lean",
                claim.claim_id,
                f"{claim.lean_file} does not declare {last_name}",
            )
        )
    header = "\n".join(text.splitlines()[:40])
    if re.search(rf"\bClaim {re.escape(claim.claim_id)}\b", header) is None:
        findings.append(
            Finding(
                "error",
                "lean",
                claim.claim_id,
                f"{claim.lean_file} must start with a docstring naming"
                f" `Claim {claim.claim_id}`",
            )
        )
    if re.search(r"\bsorry\b", _code_without_comments(text)):
        severity = "error" if claim.lean_state == "built" else "warning"
        findings.append(Finding(severity, "lean", claim.claim_id, "uses sorry"))
    return findings


################################################################
def check_lean(connection: sqlite3.Connection, repo: Path) -> list[Finding]:
    """Report Lean files and claims that do not match one to one."""
    lean = repo / "lean"
    claims = [claim for claim in list_claims(connection) if claim.lean_file]
    findings: list[Finding] = []
    owners: dict[str, list[str]] = {}
    for claim in claims:
        findings += _check_lean_claim(claim, lean)
        owners.setdefault(str(claim.lean_file), []).append(claim.claim_id)
    for lean_file, claim_ids in owners.items():
        if len(claim_ids) > 1:
            findings.append(
                Finding(
                    "error",
                    "lean",
                    lean_file,
                    f"one theorem per file, but claims {', '.join(claim_ids)} share it",
                )
            )
    library = lean / "Brocard"
    if library.is_dir():
        for path in sorted(library.rglob("*.lean")):
            relative = path.relative_to(lean).as_posix()
            if relative not in owners:
                findings.append(
                    Finding("error", "lean", relative, "belongs to no claim")
                )
    return findings


# --- Branch files --- #


################################################################
def _section(text: str, claim_id: str) -> str | None:
    """Return the body of the `### <ID>` section of a branch file, if it has one."""
    heading = re.search(rf"^### {re.escape(claim_id)}\b.*$", text, flags=re.MULTILINE)
    if heading is None:
        return None
    rest = text[heading.end() :]
    following = re.search(r"^#{1,3} ", rest, flags=re.MULTILINE)
    return rest if following is None else rest[: following.start()]


################################################################
def check_branches(connection: sqlite3.Connection, repo: Path) -> list[Finding]:
    """Report claims backed by Lean or a derivation that lack their translation."""
    findings: list[Finding] = []
    for claim in list_claims(connection):
        needs_translation = (
            claim.status in STATUSES_WITH_TRANSLATION or claim.lean_decl is not None
        )
        if not needs_translation or claim.branch is None:
            if needs_translation:
                findings.append(
                    Finding(
                        "error",
                        "branches",
                        claim.claim_id,
                        "needs a branch file for its translation",
                    )
                )
            continue
        path = repo / "branches" / claim.branch
        if not path.is_file():
            continue
        section = _section(path.read_text(encoding="utf-8"), claim.claim_id)
        if section is None:
            findings.append(
                Finding(
                    "error",
                    "branches",
                    claim.claim_id,
                    f"no `### {claim.claim_id}` section in {claim.branch}",
                )
            )
            continue
        labels = list(STATEMENT_LABELS)
        if claim.lean_decl is not None:
            labels.append(LEAN_LABEL)
        for label in labels:
            if label not in section:
                findings.append(
                    Finding(
                        "error", "branches", claim.claim_id, f"section lacks `{label}`"
                    )
                )
    return findings


# --- AI digests --- #


################################################################
def _check_digest_file(path: Path, limit: int) -> list[Finding]:
    """Report a digest file over its size cap."""
    size = path.stat().st_size
    if size > limit:
        return [
            Finding(
                "error", "digests", f"ai/{path.name}", f"{size} bytes, cap is {limit}"
            )
        ]
    return []


################################################################
def check_digests(connection: sqlite3.Connection, repo: Path) -> list[Finding]:
    """Report digests that are missing, too large, or disagree with the database."""
    ai = repo / "ai"
    claims = {claim.claim_id: claim for claim in list_claims(connection)}
    findings: list[Finding] = []
    digest = ai / "DIGEST.md"
    if not digest.is_file():
        findings.append(Finding("error", "digests", "ai/DIGEST.md", "missing"))
    else:
        findings += _check_digest_file(digest, DIGEST_MAX_BYTES)
        digest_text = digest.read_text(encoding="utf-8")
        for claim in claims.values():
            if claim.depth > DIGEST_MAX_DEPTH:
                continue
            expected = f"{claim.claim_id} [{claim.status}]"
            if not re.search(
                rf"^{re.escape(expected)}", digest_text, flags=re.MULTILINE
            ):
                findings.append(
                    Finding(
                        "error",
                        "digests",
                        "ai/DIGEST.md",
                        f"no line starting `{expected}`",
                    )
                )
    for claim_id in claims:
        if not (ai / f"{claim_id}.md").is_file():
            findings.append(
                Finding(
                    "error",
                    "digests",
                    f"ai/{claim_id}.md",
                    "missing; run `claims digests`",
                )
            )
    for path in sorted(ai.glob("*.md")):
        if path.name == "DIGEST.md":
            continue
        findings += _check_digest_file(path, NODE_DIGEST_MAX_BYTES)
        owner = claims.get(path.stem)
        if owner is None:
            findings.append(
                Finding("error", "digests", f"ai/{path.name}", "belongs to no claim")
            )
            continue
        content = path.read_text(encoding="utf-8")
        if is_generated_digest(content) and content != render_node_digest(
            connection, owner
        ):
            findings.append(
                Finding(
                    "error",
                    "digests",
                    f"ai/{path.name}",
                    "out of date; run `claims digests`",
                )
            )
        first_line = content.splitlines()[:1]
        expected_start = f"id={owner.claim_id} status={owner.status}"
        if not first_line or first_line[0].split()[:2] != expected_start.split():
            findings.append(
                Finding(
                    "error",
                    "digests",
                    f"ai/{path.name}",
                    f"first line must start `{expected_start}`",
                )
            )
    return findings


# --- Dump and working copy --- #


################################################################
def check_working_copy(repo: Path) -> list[Finding]:
    """Report a working database that differs from the committed dump.

    A missing working database is fine: it is rebuilt from claims.sql on demand.
    """
    path = repo / DATABASE_NAME
    if not path.is_file():
        return []
    # Read-only, so the check never changes the project.
    working = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        working_text = dump_text(working)
    except sqlite3.DatabaseError as error:
        return [Finding("error", "claims", DATABASE_NAME, f"unreadable: {error}")]
    finally:
        working.close()
    committed = (repo / DUMP_NAME).read_text(encoding="utf-8")
    if working_text != committed:
        return [
            Finding(
                "error",
                "claims",
                DATABASE_NAME,
                f"differs from {DUMP_NAME}; the dump is the source of truth",
            )
        ]
    return []


# --- Entry point --- #


################################################################
def run_checks(repo: Path) -> int:
    """Print every finding and return the exit code (1 when there is an error).

    The claims are read from claims.sql, the committed source of truth, so the check
    works in a fresh checkout that has no working database yet.
    """
    findings: list[Finding] = []
    try:
        connection = load_dump(repo)
    except ClaimsError as error:
        findings.append(Finding("error", "claims", DUMP_NAME, str(error)))
    else:
        try:
            findings += check_working_copy(repo)
            for check in (
                check_claims,
                check_generated,
                check_lean,
                check_branches,
                check_digests,
            ):
                findings += check(connection, repo)
        finally:
            connection.close()
    for finding in findings:
        print(finding.line())
    errors = sum(1 for finding in findings if finding.severity == "error")
    warnings = len(findings) - errors
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0
