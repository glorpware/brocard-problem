"""Build the Lean project and audit the axioms of every Lean-backed claim."""

# --- Imports --- #
import re
import shutil
import sqlite3
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from brocard_tools.database import (
    ClaimsError,
    list_claims,
    record_failed_lean_audit,
    set_lean_state,
)
from brocard_tools.model import STANDARD_AXIOMS

# --- Configuration --- #

# -- Lean output -- #
# `#print axioms` writes either of these; lake and lean prefix them differently, so the
# patterns are searched for rather than anchored.
AXIOM_REPORT = re.compile(
    r"'(?P<name>[^'\n]+)' (?:does not depend on any axioms\b|"
    r"depends on axioms:\s*\[(?P<axioms>[^\[\]']*)\])"
)
SORRY_AXIOM = "sorryAx"
AUDIT_FILE = "Audit.lean"
OUTPUT_TAIL_LINES = 40

# -- Lake -- #
# elan is installed without changing PATH, so look in its own folder too.
ELAN_LAKE = Path.home() / ".elan" / "bin" / "lake"


# --- Types --- #


################################################################
@dataclass
class VerifyReport:
    """What `claims lean-verify` found."""

    build_ok: bool
    build_output: str = ""
    built: list[str] = field(default_factory=list)
    not_built: dict[str, str] = field(default_factory=dict)
    audit_error: str | None = None


# --- Parsing --- #


################################################################
def parse_axiom_report(output: str) -> dict[str, tuple[str, ...]]:
    """Return the axioms each audited declaration depends on, from Lean's output."""
    report: dict[str, tuple[str, ...]] = {}
    for match in AXIOM_REPORT.finditer(output):
        # Lean wraps long axiom lists across several lines.
        names = (match.group("axioms") or "").split(",")
        report[match.group("name")] = tuple(
            name.strip() for name in names if name.strip()
        )
    return report


################################################################
def judge_axioms(axioms: tuple[str, ...]) -> str | None:
    """Return why the axioms are not acceptable, or None when they are standard."""
    extra = [axiom for axiom in axioms if axiom not in STANDARD_AXIOMS]
    if not extra:
        return None
    if SORRY_AXIOM in extra:
        return "depends on sorry"
    return "depends on non-standard axioms: " + ", ".join(extra)


# --- Running Lean --- #


################################################################
def default_lake() -> str:
    """Return the `lake` on PATH, or elan's own copy when PATH has none."""
    found = shutil.which("lake")
    if found is not None:
        return found
    return str(ELAN_LAKE) if ELAN_LAKE.exists() else "lake"


################################################################
def _run(command: list[str], lean_dir: Path) -> subprocess.CompletedProcess[str]:
    """Run a Lake command in the Lean project and capture its output."""
    return subprocess.run(
        command, cwd=lean_dir, capture_output=True, text=True, check=False
    )


################################################################
def verify(
    connection: sqlite3.Connection, lean_dir: Path, lake: str = "lake"
) -> VerifyReport:
    """Build the project, audit axioms, and record each claim's Lean state.

    A claim's declaration counts as built only when the whole project builds and the
    declaration depends on standard axioms alone. Nothing changes if the build fails.
    """
    build = _run([lake, "build"], lean_dir)
    build_text = build.stdout + build.stderr
    tail = "\n".join(build_text.splitlines()[-OUTPUT_TAIL_LINES:])
    if build.returncode != 0:
        return VerifyReport(build_ok=False, build_output=tail)
    audit = _run([lake, "env", "lean", AUDIT_FILE], lean_dir)
    audit_text = audit.stdout + audit.stderr
    if audit.returncode != 0:
        tail = "\n".join(audit_text.splitlines()[-OUTPUT_TAIL_LINES:])
        return VerifyReport(build_ok=True, audit_error=tail)
    report = parse_axiom_report(audit_text)
    result = VerifyReport(build_ok=True, build_output=tail)
    for claim in list_claims(connection):
        if claim.lean_decl is None:
            continue
        axioms = report.get(claim.lean_decl)
        why_not = (
            "declaration missing from the audit"
            if axioms is None
            else judge_axioms(axioms)
        )
        if why_not is not None:
            record_failed_lean_audit(connection, claim.claim_id, why_not)
            result.not_built[claim.claim_id] = why_not
            continue
        try:
            set_lean_state(connection, claim.claim_id, "built")
            result.built.append(claim.claim_id)
        except ClaimsError as error:
            result.not_built[claim.claim_id] = str(error)
    return result
