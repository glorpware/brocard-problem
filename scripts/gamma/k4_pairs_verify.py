r"""Certify adjacent-factorial proximity through one million starting indices.

The two unchanged K4 interval algorithms decide the factorial events separately.
This driver also evaluates (N+1)! so the last counted pair starts at N.

Usage, from the repository root:
    python3 -I scripts/gamma/k4_pairs_verify.py --through 1000000 \
        --output docs/data/k4-pairs-1000000.json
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


def snapshot_indices(through: int) -> set[int]:
    """Include the legacy cutoffs and two exact integer grids over base cycles."""
    cutoffs = {n for n in CUTOFFS if n <= through} | {through}
    for base, anchor in ((2, 2**18), (3, 3**11)):
        cutoffs.update(
            n
            for step in range(65)
            if (n := anchor + (base - 1) * anchor * step // 64) <= through
        )
    return cutoffs


def reconstruct_pairs(through: int, progress: int = 100_000) -> dict[str, Any]:
    """Compare every marginal and adjacent indicator and retain compact evidence."""
    if not 1 <= through <= 1_000_000:
        raise ValueError("The finite scope is 1 <= starting index <= 1000000.")
    cumulative = CumulativeLog()
    stirling = StirlingLog()
    width = len(BASES) * len(TOLERANCES)
    count_a = [0] * width
    count_b = [0] * width
    marginal_hashes = hashlib.sha256(), hashlib.sha256()
    pair_hashes = hashlib.sha256(), hashlib.sha256()
    cutoffs = snapshot_indices(through)
    snapshots = []
    previous_a = previous_b = 0
    started = perf_counter()
    for factorial_index in range(1, through + 2):
        mask_a = cumulative.mask(factorial_index)
        mask_b = stirling.mask(factorial_index)
        if mask_a != mask_b:
            raise ArithmeticError(f"Marginal disagreement at n={factorial_index}")
        if factorial_index <= 257 and mask_a != exact_mask(factorial_index):
            raise ArithmeticError(f"Integer control failed at n={factorial_index}")
        for digest, mask in zip(marginal_hashes, (mask_a, mask_b), strict=True):
            digest.update(mask.to_bytes(2, "little"))
        if factorial_index > 1:
            n = factorial_index - 1
            pair_a = previous_a & mask_a
            pair_b = 0
            for index in range(width):
                count_a[index] += (pair_a >> index) & 1
                present = bool(previous_b & (1 << index)) and bool(
                    mask_b & (1 << index)
                )
                count_b[index] += int(present)
                if present:
                    pair_b |= 1 << index
            if pair_a != pair_b:
                raise ArithmeticError(f"Adjacent disagreement at starting index {n}")
            for digest, mask in zip(pair_hashes, (pair_a, pair_b), strict=True):
                digest.update(mask.to_bytes(2, "little"))
            if n in cutoffs:
                snapshots.append(
                    {
                        "last_starting_index": n,
                        "last_factorial_index": n + 1,
                        "counts": {
                            f"base_{base}": count_a[
                                i * len(TOLERANCES) : (i + 1) * len(TOLERANCES)
                            ]
                            for i, base in enumerate(BASES)
                        },
                        "cumulative_pair_sha256": pair_hashes[0].hexdigest(),
                        "stirling_pair_sha256": pair_hashes[1].hexdigest(),
                    }
                )
            if progress and n % progress == 0:
                print(
                    f"Certified pairs through {n:,}; {perf_counter() - started:.1f} s",
                    flush=True,
                )
        previous_a, previous_b = mask_a, mask_b
    if count_a != count_b:
        raise ArithmeticError("Independent adjacent-count accumulators disagree.")
    sources = (
        "k4_common.py",
        "k4_cumulative.py",
        "k4_stirling.py",
        "k4_pairs_verify.py",
    )
    return {
        "schema_version": 1,
        "claim": "K4.17",
        "starting_indices": {"first": 1, "last": through},
        "factorial_indices": {"first": 1, "last": through + 1},
        "event": (
            "E_b(n,d) and E_b(n+1,d), where E_b(n,d) means "
            "exists integer j>=0: abs(b**j-factorial(n)) <= d*factorial(n)"
        ),
        "endpoint_convention": "closed; each factorial uses its own relative window",
        "bases": list(BASES),
        "tolerances": [f"{a}/{b}" for a, b in TOLERANCES],
        "marginal_indicator_comparisons": (through + 1) * width,
        "adjacent_indicator_comparisons": through * width,
        "mismatches": 0,
        "exact_integer_control_starting_through": min(256, through),
        "stream_encoding": (
            "one uint16 little endian per starting n; "
            "bit=8*base_index+tolerance_index, set iff both factorial events hold"
        ),
        "snapshot_grid": (
            "legacy cutoffs and through; "
            "floor(2**18*(1+k/64)) and floor(3**11*(1+2*k/64)), 0<=k<=64; "
            "only horizons <= through"
        ),
        "methods": {
            "cumulative": {
                "decimal_precision": cumulative.context.prec,
                "scale": str(cumulative.scale),
                "final_log_interval_width_numerator": cumulative.upper
                - cumulative.lower,
                "fallbacks": cumulative.fallbacks,
            },
            "stirling": {
                "decimal_precision": stirling.nearest.prec,
                "anchor": stirling.anchor,
                "remainder_bound": "0 < R(n) < 1/(1188*n**9)",
                "max_log_interval_width": str(stirling.max_width),
                "fallbacks": stirling.fallbacks,
            },
        },
        "marginal_stream_sha256": {
            "cumulative": marginal_hashes[0].hexdigest(),
            "stirling": marginal_hashes[1].hexdigest(),
        },
        "pair_stream_sha256": {
            "cumulative": pair_hashes[0].hexdigest(),
            "stirling": pair_hashes[1].hexdigest(),
        },
        "snapshots": snapshots,
        "python_version": platform.python_version(),
        "source_sha256": {
            f"{SOURCE_FOLDER}/{filename}": hashlib.sha256(
                Path(__file__).with_name(filename).read_bytes()
            ).hexdigest()
            for filename in sources
        },
    }


def main() -> None:
    """Run the finite adjacent-pair verification and write its JSON certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1_000_000)
    parser.add_argument("--progress", type=int, default=100_000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = reconstruct_pairs(args.through, args.progress)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {args.output}; all adjacent indicators agree.", flush=True)


if __name__ == "__main__":
    main()
