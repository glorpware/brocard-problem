r"""Reconstruct K4.4 by two rigorous methods, comparing every event indicator.

Usage, from the repository root:
    python3 -I scripts/gamma/k4_verify.py --through 1000000 \
        --output docs/data/k4-counts-1000000.json
Only a compact report is retained. The complete event streams are compared in
memory and hashed; no large output data or unbounded mathematical claim is made.
"""

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path
from time import perf_counter
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from k4_common import BASES, CUTOFFS, TOLERANCES, exact_mask
from k4_cumulative import CumulativeLog
from k4_stirling import StirlingLog

# The report names each hashed script by its path from the repository root.
SOURCE_FOLDER = "scripts/gamma"


def add_counts(counts: list[list[int]], mask: int) -> None:
    """Accumulate two marginal counts and their intersection from a mask."""
    for index in range(len(TOLERANCES)):
        first = (mask >> index) & 1
        second = (mask >> (index + len(TOLERANCES))) & 1
        counts[0][index] += first
        counts[1][index] += second
        counts[2][index] += first & second


def reconstruct(through: int, progress: int = 100_000) -> dict[str, Any]:
    """Compare both methods at every index and return reproducible evidence."""
    if not 1 <= through <= 1_000_000:
        raise ValueError("The documented finite scope is 1 <= n <= 1000000.")
    cumulative = CumulativeLog()
    stirling = StirlingLog()
    count_a = [[0] * len(TOLERANCES) for _ in range(3)]
    count_b = [[0] * len(TOLERANCES) for _ in range(3)]
    hashes = hashlib.sha256(), hashlib.sha256()
    snapshots = []
    cutoffs = {*[n for n in CUTOFFS if n <= through], through}
    start = perf_counter()
    for n in range(1, through + 1):
        mask_a, mask_b = cumulative.mask(n), stirling.mask(n)
        if mask_a != mask_b:
            raise ArithmeticError(f"Methods disagree at n={n}: {mask_a} != {mask_b}")
        if n <= 256 and mask_a != exact_mask(n):
            raise ArithmeticError(f"Exact integer control disagrees at n={n}")
        for digest, mask in zip(hashes, (mask_a, mask_b), strict=True):
            digest.update(mask.to_bytes(2, "little"))
        add_counts(count_a, mask_a)
        add_counts(count_b, mask_b)
        if n in cutoffs:
            snapshots.append(
                {
                    "n": n,
                    "counts": {
                        "base_2": count_a[0].copy(),
                        "base_3": count_a[1].copy(),
                        "joint_2_3": count_a[2].copy(),
                    },
                    "cumulative_sha256": hashes[0].hexdigest(),
                    "stirling_sha256": hashes[1].hexdigest(),
                }
            )
        if progress and n % progress == 0:
            print(
                f"Certified through {n:,}; {perf_counter() - start:.1f} s", flush=True
            )
    if count_a != count_b:
        raise ArithmeticError("Independent count accumulators disagree.")
    scripts = ("k4_common.py", "k4_cumulative.py", "k4_stirling.py", "k4_verify.py")
    source_hashes = {
        f"{SOURCE_FOLDER}/{filename}": hashlib.sha256(
            Path(__file__).with_name(filename).read_bytes()
        ).hexdigest()
        for filename in scripts
    }
    return {
        "schema_version": 1,
        "claim": "K4.4",
        "range": {"first": 1, "last": through},
        "event": "exists integer j>=0: abs(b**j-factorial(n)) <= delta*factorial(n)",
        "endpoint_convention": "closed; rational tolerances are exact",
        "bases": list(BASES),
        "tolerances": [f"{a}/{b}" for a, b in TOLERANCES],
        "indicator_comparisons": through * len(BASES) * len(TOLERANCES),
        "mismatches": 0,
        "exact_integer_control_through": min(256, through),
        "stream_encoding": (
            "one uint16 little endian per n; bit=8*base_index+tolerance_index"
        ),
        "methods": {
            "cumulative": {
                "description": (
                    "Outward ln(k) enclosures summed in exact fixed-point integers"
                ),
                "decimal_precision": cumulative.context.prec,
                "scale": str(cumulative.scale),
                "final_log_interval_width_numerator": cumulative.upper
                - cumulative.lower,
                "fallbacks": cumulative.fallbacks,
            },
            "stirling": {
                "description": (
                    "Direct four-term Stirling enclosure with signed remainder; "
                    "shares Decimal.ln with the cumulative method"
                ),
                "decimal_precision": stirling.nearest.prec,
                "anchor": stirling.anchor,
                "remainder_bound": "0 < R(n) < 1/(1188*n**9)",
                "max_log_interval_width": str(stirling.max_width),
                "fallbacks": stirling.fallbacks,
            },
        },
        "snapshots": snapshots,
        "legacy_ten_percent_counts": {
            "n": 1_000_000,
            "base_2": 289_359,
            "base_3": 182_010,
            "joint_2_3": 52_876,
        },
        "python_version": platform.python_version(),
        "source_sha256": source_hashes,
    }


def main() -> None:
    """Run the bounded reconstruction and save the compact JSON report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1_000_000)
    parser.add_argument("--progress", type=int, default=100_000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = reconstruct(args.through, args.progress)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {args.output}; all event indicators agree.", flush=True)


if __name__ == "__main__":
    main()
