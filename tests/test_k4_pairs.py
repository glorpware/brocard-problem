"""Exact integer and index-boundary checks for adjacent factorial certificates."""

import hashlib
import runpy
from pathlib import Path

import pytest

_script = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/k4_pairs_verify.py")
)
_common = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/k4_common.py")
)
reconstruct_pairs = _script["reconstruct_pairs"]
snapshot_indices = _script["snapshot_indices"]
exact_event = _common["exact_event"]
BASES = _common["BASES"]
TOLERANCES = _common["TOLERANCES"]


def test_last_starting_index_includes_next_factorial() -> None:
    """A horizon of one tests (1!,2!), with explicit exact expected events."""
    report = reconstruct_pairs(1, progress=0)
    snapshot = report["snapshots"][-1]
    assert snapshot["counts"]["base_2"] == [1] * 8
    assert snapshot["counts"]["base_3"] == [0] * 6 + [1, 1]
    assert report["starting_indices"] == {"first": 1, "last": 1}
    assert report["factorial_indices"] == {"first": 1, "last": 2}
    assert report["marginal_indicator_comparisons"] == 32
    assert report["adjacent_indicator_comparisons"] == 16


def test_pair_counts_and_stream_against_exact_integers() -> None:
    """Build every pair directly from exact factorial comparisons through 500."""
    horizon = 500
    report = reconstruct_pairs(horizon, progress=0)
    expected = {f"base_{b}": [0] * len(TOLERANCES) for b in BASES}
    digest = hashlib.sha256()
    for n in range(1, horizon + 1):
        bits = []
        for base in BASES:
            for index, (num, den) in enumerate(TOLERANCES):
                present = exact_event(n, base, num, den) and exact_event(
                    n + 1, base, num, den
                )
                expected[f"base_{base}"][index] += int(present)
                bits.append(int(present))
        value = sum(bit * 2**index for index, bit in enumerate(bits))
        digest.update(value.to_bytes(2, "little"))
    assert report["snapshots"][-1]["counts"] == expected
    assert report["pair_stream_sha256"] == {
        "cumulative": digest.hexdigest(),
        "stirling": digest.hexdigest(),
    }
    assert report["mismatches"] == 0
    for filename, recorded in report["source_sha256"].items():
        path = Path(__file__).resolve().parents[1] / "scripts" / filename
        assert hashlib.sha256(path.read_bytes()).hexdigest() == recorded


def test_snapshot_grid_uses_exact_integer_horizons() -> None:
    """Both full base cycles and the inclusive final horizon are recorded."""
    full = snapshot_indices(1_000_000)
    assert {1000, 10000, 100000, 1_000_000, 2**18, 2**19, 3**11, 3**12} <= full
    assert snapshot_indices(19) == {19}
    assert max(full) == 1_000_000


@pytest.mark.parametrize("horizon", [0, -1, 1_000_001])
def test_pair_range_is_bounded(horizon: int) -> None:
    """Reject input outside the declared domain before evaluating a factorial."""
    with pytest.raises(ValueError, match="finite scope"):
        reconstruct_pairs(horizon, progress=0)
