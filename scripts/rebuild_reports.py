"""Rebuild the optional Brocard reports and verify their original SHA-256 values."""

# --- Imports --- #

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

# --- Configuration --- #

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "computations"
MANIFEST = json.loads((DOCS / "report-manifest.json").read_bytes())
NAMES = ("profiles", "factor-assignment", "free-mass", "core-syndrome", "dyadic-root")

# --- Generators --- #


################################################################
def generate(name: str) -> bytes:
    """Run the original command in isolation from any previous report."""
    if name in ("core-syndrome", "dyadic-root", "free-mass"):
        script = "scripts/side/n4_" + name.replace("-", "_") + "_audit.mjs"
        bounds = ["4", "8000"]
        if name == "free-mass":
            bounds = ["8000", "4", "docs/computations/character-core-crt.csv"]
        return subprocess.check_output(["node", script, *bounds], cwd=ROOT)
    with tempfile.TemporaryDirectory() as work:
        if name == "profiles":
            script = "scripts/generalized/gcd_gap_frontier.py"
            bounds = ["--limit", "300", "--extra", "500", "1000", "2000"]
            output = Path(work) / "frontier"
        elif name == "factor-assignment":
            script = "scripts/side/n4_factor_assignment_audit.py"
            bounds = ["--through", "3000", "--brute-through", "50"]
            output = Path(work) / "factor-assignment.json"
        else:
            raise ValueError(name)
        subprocess.run(
            [sys.executable, "-B", script, *bounds, "--output", str(output)],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            check=True,
        )
        if name == "profiles":
            summary = (DOCS / "gcd-gap-frontier" / "summary.json").read_bytes()
            if (output / "summary.json").read_bytes() != summary:
                raise ValueError("gcd-gap frontier summary mismatch")
            output = output / "profiles.csv"
        return output.read_bytes()


################################################################
def verified_report(name: str, raw: bytes) -> bytes:
    """Reattach original run metadata where applicable and verify every byte."""
    record = MANIFEST[name]
    if "header" in record:
        rows = json.loads(raw)["rows"]
        if [row[0] for row in rows] != list(range(4, 8001)):
            raise ValueError(f"{name}: unexpected index coverage")
        report = {**record["header"], "rows": rows}
        raw = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode()
    if hashlib.sha256(raw).hexdigest() != record["sha256"]:
        raise ValueError(f"{name}: SHA-256 mismatch")
    return raw


################################################################
def rebuild(name: str) -> None:
    """Check a new run before creating the file, leaving existing data alone."""
    target = ROOT / MANIFEST[name]["path"]
    print(f"Rebuilding {name}", flush=True)
    result = verified_report(name, generate(name))
    if target.exists():
        if target.read_bytes() != result:
            raise FileExistsError(f"Existing file differs, left untouched: {target}")
    else:
        with target.open("xb") as stream:
            stream.write(result)
    print(f"Verified {target.relative_to(ROOT)}", flush=True)


# --- Entry point --- #


################################################################
def main() -> None:
    """Select one report or rebuild the entire set."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=NAMES, help="rebuild just this report")
    selected = parser.parse_args().only
    for name in NAMES:
        if selected is None or name == selected:
            rebuild(name)


if __name__ == "__main__":
    main()
