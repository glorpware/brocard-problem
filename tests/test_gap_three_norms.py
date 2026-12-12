"""Endpoint, parity and method controls for the distance-three norm filter."""

# --- Imports --- #
import json
import sys
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "distances"))
try:
    import gap_three_norms as check
finally:
    sys.path.pop(0)

# --- Tests --- #


################################################################
@pytest.mark.parametrize(("low", "high"), [(0, 3), (2, 1)])
def test_bad_intervals(low: int, high: int) -> None:
    """Reject zero and empty domains before starting either computation."""
    for method in (check.norm_mask, check.valuation_mask):
        with pytest.raises(ValueError, match="nonempty"):
            method(low, high)
    with pytest.raises(ValueError, match="positive"):
        check.window(low, high - low + 1)


################################################################
def test_norm_signs_and_inert_primes() -> None:
    """Test inert, split, ramified, even powers and a negative norm."""
    expected = {1, 2, 4, 7, 8, 9, 14, 16, 17, 18, 23, 25, 28, 31, 32}
    for method in (check.valuation_mask, check.norm_mask):
        assert {k for k, keep in enumerate(method(1, 32), 1) if keep} == expected
        for k in range(1, 33):
            assert method(k, k) == bytes([k in expected])


################################################################
def test_window_joins_and_squares() -> None:
    """Exercise exact endpoints, consecutive triples and the off-center squares."""
    assert check.window(6, 1)["triples"] == 1
    assert check.window(6, 1)["after_square_filter"] == 0
    assert check.window(70, 1)["first_five_after_both"] == [70]
    assert check.window(573, 3)["triples"] == 3
    assert check.window(573, 3)["after_square_filter"] == 0
    assert check.window(1, 5)["triples"] == 0


################################################################
def test_disagreement_is_fatal(monkeypatch: pytest.MonkeyPatch) -> None:
    """Check that a corrupted mask cannot be reported as a successful replay."""
    monkeypatch.setattr(check, "norm_mask", lambda low, high: bytearray(high - low + 1))
    with pytest.raises(ArithmeticError, match="masks disagree"):
        check.window(70, 1)


################################################################
def test_reference_windows(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Pin the two small reference windows without scheduling a large scan."""
    monkeypatch.setattr(sys, "argv", ["gap_three_norms.py"])
    check.main()
    rows = json.loads(capsys.readouterr().out)
    assert [(r["triples"], r["after_square_filter"]) for r in rows] == [
        (584, 527),
        (189, 189),
    ]
    assert rows[0]["mask_sha256"] == (
        "288617c44ec24398e937688850161171d28cfc5bff3191ded11a8f6de7b57d90"
    )
    assert rows[1]["first_five_after_both"][0] == 1_000_000_006


################################################################
def test_corrupt_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fail if both masks agree but use a nonbinary value for a true bit."""

    def bad_encoding(low: int, high: int) -> bytearray:
        """Return truthy flags without the byte used for a valid term."""
        return bytearray([2]) * (high - low + 1)

    monkeypatch.setattr(check, "valuation_mask", bad_encoding)
    monkeypatch.setattr(check, "norm_mask", bad_encoding)
    with pytest.raises(ArithmeticError, match="triple positions disagree"):
        check.window(70, 1)


################################################################
def test_shifted_square_boundary(monkeypatch: pytest.MonkeyPatch) -> None:
    """Detect a false square in [70,74] by the independent root enumeration."""
    monkeypatch.setattr(check, "isqrt", lambda x: 9 if x == 74 else isqrt(x))
    with pytest.raises(ArithmeticError, match="square controls disagree"):
        check.window(70, 1)


################################################################
def test_large_window_arguments(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Check the target endpoints without repeating the full calculation."""

    def bounds(first: int, count: int) -> list[int]:
        """Simulate the command's report with only the inclusive endpoints."""
        return [first, first + count - 1]

    monkeypatch.setattr(check, "window", bounds)
    monkeypatch.setattr(sys, "argv", ["gap_three_norms.py", "--large"])
    check.main()
    assert json.loads(capsys.readouterr().out)[2] == [10**15 + 1, 10**15 + 10**6]
