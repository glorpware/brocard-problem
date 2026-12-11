"""Reproduce rejection of incomplete or corrupted A8.67 prime certificates."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def mutations(text: str) -> dict[str, str]:
    """Prepare eleven targeted failures from the complete selected input."""
    lines = text.splitlines()
    header, rows = lines[0], lines[1:]

    def assemble(selected: list[str]) -> str:
        return header + "\n" + "\n".join(selected) + "\n"

    bad_residue = rows.copy()
    fields = bad_residue[0].split("\t")
    fields[5] = str(int(fields[5]) + 1)
    bad_residue[0] = "\t".join(fields)
    bad_depth = rows.copy()
    fields = bad_depth[0].split("\t")
    fields[7] = str(int(fields[7]) + 1)
    bad_depth[0] = "\t".join(fields)
    bad_control = rows.copy()
    position = next(i for i, row in enumerate(rows) if row.startswith("41\t"))
    fields = bad_control[position].split("\t")
    fields[6], fields[7] = "1", "42"
    bad_control[position] = "\t".join(fields)
    return {
        "empty": "",
        "header_only": header + "\n",
        "wrong_header": "incorrect header\n" + "\n".join(rows) + "\n",
        "blank_row": assemble(["", *rows]),
        "malformed_row": assemble(["not a certificate row"]),
        "trailing_token": assemble([rows[0] + "\textra", *rows[1:]]),
        "duplicate_row": assemble([*rows, rows[0]]),
        "missing_last_row": assemble(rows[:-1]),
        "wrong_residue": assemble(bad_residue),
        "wrong_depth": assemble(bad_depth),
        "rejection_claim_for_control": assemble(bad_control),
    }


def main() -> None:
    """Run the supplied verifier and retain every observed rejection."""
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("verifier", type=Path)
    parser.add_argument(
        "--tsv", type=Path, default=root / "docs/data/A8-cubic-gap-primes.tsv"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=root / "docs/data/A8-cubic-gap-rejection-checks.json",
    )
    args = parser.parse_args()
    checks = []
    for label, payload in mutations(args.tsv.read_text()).items():
        result = subprocess.run(
            [str(args.verifier.resolve())],
            input=payload,
            text=True,
            capture_output=True,
            check=False,
            timeout=60,
        )
        assert result.returncode != 0, f"invalid certificate accepted: {label}"
        assert result.stderr.startswith("certificate verification failed:"), label
        checks.append(
            {
                "case": label,
                "exit_code": result.returncode,
                "stderr": result.stderr.strip(),
            }
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(checks, indent=2) + "\n")
    print(f"{len(checks)} incomplete or corrupted certificate inputs rejected")


if __name__ == "__main__":
    main()
