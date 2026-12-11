"""Replay all 49 higher-order H3 certificate inputs and compare exact digests."""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from h3_laurent_certificates import (
    CertificateInput,
    CertificateReport,
    read_certificate_inputs,
    require,
    run_one,
)

# --- Helpers --- #


################################################################
def digest(report: CertificateReport) -> str:
    """Canonical JSON digest, independent of output formatting."""
    return hashlib.sha256(
        json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


# --- Computation --- #


################################################################
def run(
    task: tuple[CertificateInput, str, dict[str, object], Path],
) -> tuple[int, int, str]:
    """Independently replay one input/method and verify its retained report."""
    row, method, expected, engine = task
    report = run_one(row, method, engine)
    label = f"{row['k']}/{row['A']}/{method}"
    require(report["complete"] and not report["tail_survivors"], label)
    require(report["algebra_sha256"] == expected["algebra_sha256"], label)
    require(report["tail_count"] == expected["tail_" + method], label)
    require(report["solutions"] == expected["solutions"], label)
    require(digest(report) == expected["report_" + method + "_sha256"], label)
    print(label, "PASS", flush=True)
    return row["k"], row["A"], method


# --- Entry point --- #


################################################################
def main() -> None:
    """Replay all batches; a missing row or mismatching digest is fatal."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--words", type=Path, required=True)
    parser.add_argument("--bytes", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument(
        "--data",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "docs" / "data",
    )
    args = parser.parse_args()
    files = [args.data / f"h3-laurent-input-{i:02}.json" for i in range(1, 9)]
    files.append(args.data / "h3-laurent-length46-zero.json")
    rows = [row for path in files for row in read_certificate_inputs(path)]
    summary = json.loads(
        (args.data / "h3-laurent-verification-summary.json").read_text(encoding="utf-8")
    )
    require(len(rows) == len(summary) == 49, "incorrect input count")
    require(
        [(r["k"], r["A"], len(r["q"]) - 1) for r in rows]
        == [(r["k"], r["A"], r["degree"]) for r in summary],
        "row mismatch",
    )
    tasks = [
        (r, m, s, engine)
        for r, s in zip(rows, summary, strict=True)
        for m, engine in (("A", args.words), ("B", args.bytes))
    ]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        completed = list(pool.map(run, tasks))
    require(len(completed) == 98, "incomplete replay")
    print("98 complete report hashes matched", flush=True)


if __name__ == "__main__":
    main()
