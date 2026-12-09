"""Build the Lean project and audit the axioms of every Lean-backed claim."""

# --- Imports --- #
import re
import shutil
import sqlite3
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from brocard_tools.database import ClaimsError, list_claims, set_lean_state
from brocard_tools.model import STANDARD_AXIOMS

# --- Configuration --- #

# -- Lean output -- #
# `#print axioms` writes either of these, with optional prefixes and wrapped lists.
# Search the entire output; a nested opening bracket starts a different report.
AXIOMS_LINE = re.compile(
    r"'(?P<name>[^'\r\n]+)' depends on axioms:\s*\[(?P<axioms>[^\[\]]*)\]"
)
NO_AXIOMS_LINE = re.compile(r"'(?P<name>[^'\r\n]+)' does not depend on any axioms")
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


# --- Parsing --- #


################################################################
def parse_axiom_report(output: str) -> dict[str, tuple[str, ...]]:
    """Return the axioms each audited declaration depends on, from Lean's output."""
    report: dict[str, tuple[str, ...]] = {}
    matches = sorted(
        [*AXIOMS_LINE.finditer(output), *NO_AXIOMS_LINE.finditer(output)],
        key=lambda match: match.start(),
    )
    for found in matches:
        raw_axioms = found.groupdict().get("axioms")
        axioms = (
            tuple(axiom.strip() for axiom in raw_axioms.split(",") if axiom.strip())
            if raw_axioms is not None
            else ()
        )
        report[found.group("name")] = axioms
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
    report = parse_axiom_report(audit.stdout + audit.stderr)
    result = VerifyReport(build_ok=True, build_output=tail)
    for claim in list_claims(connection):
        if claim.lean_decl is None:
            continue
        axioms = report.get(claim.lean_decl)
        if axioms is None:
            result.not_built[claim.claim_id] = "declaration missing from the audit"
            continue
        why_not = judge_axioms(axioms)
        if why_not is not None:
            result.not_built[claim.claim_id] = why_not
            continue
        try:
            set_lean_state(connection, claim.claim_id, "built")
            result.built.append(claim.claim_id)
        except ClaimsError as error:
            result.not_built[claim.claim_id] = str(error)
    return result
