"""Check the cubic frontier witness summary at empty and tied maxima."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/arithmetic"))
try:
    from cubic_frontier import summarize
finally:
    sys.path.pop(0)


def test_absent_square_witness_and_tied_cubic_witnesses() -> None:
    """Zero denotes a missing witness, and genuine ties retain every index."""
    summary, _ = summarize(20, 3, 5, [], [2, 0, 2], [0, 0, 0])
    assert summary["max_cubic_indices"] == [20, 22]
    assert summary["max_square_offset"] == 0
    assert summary["max_square_indices"] == []
