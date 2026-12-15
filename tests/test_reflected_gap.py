"""Independent endpoint, polynomial and corruption tests for U1.25 and U1.26."""

# --- Imports --- #
import json
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/reflected_gap.py"
GAP = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_complete_gap_certificate() -> None:
    """Verify all eight cases and check the endpoints and repeated factors."""
    values = GAP["verify"](GAP["DATA"])
    assert values[:4] == [1, 8, 19 * 103, 2**11 * 589933]
    assert len(values) == 8
    assert values[-1] == (
        2**28
        * 11
        * 13691
        * 974168807
        * 1132148153307582377938915197944554246925894253523
    )
    assert [i for i, d in enumerate(values, 1) if d % 9 == 0] == [7]


################################################################
def test_determinants_and_powers() -> None:
    """Cover swaps, singular matrices and the independent binary exponent loop."""
    det = GAP["elimination"]
    assert det([[0, 5], [2, 1]]) == -10
    assert det([[1, 2, 3], [2, 4, 6], [3, 6, 9]]) == 0
    assert det([[2, 1, 0], [1, 3, 1], [1, 4, 5]]) == 18
    for m in range(1, 12):
        assert GAP["sylvester"](m) == GAP["newton"](m)
    for n in (3, 4, 7, 11, 77):
        for base in (-7, 0, 2):
            for exponent in (0, 1, 17, 1001):
                assert GAP["binary_power"](base, exponent, n) == pow(base, exponent, n)


################################################################
def test_bad_identity_and_shape(tmp_path: Path) -> None:
    """Check that the polynomial and degree tests reject separate corruptions."""
    path = tmp_path / "bad.json"
    data = json.loads(GAP["DATA"].read_text(encoding="utf-8"))
    data["cases"][2]["left"][1] += 1
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ArithmeticError, match=r"bad identity at m=3, t=1"):
        GAP["verify"](path)
    with pytest.raises(ValueError, match="degree limit"):
        GAP["identity"](2, [-4], [1, 0, 0], 8)
    data["cases"].pop()
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="missing or extra gaps"):
        GAP["verify"](path)


################################################################
def test_bad_factorization(tmp_path: Path) -> None:
    """A missing factor and a composite with the right product must both fail."""
    path = tmp_path / "bad.json"
    data = json.loads(GAP["DATA"].read_text(encoding="utf-8"))
    for factors, reason in [
        ([19], "discriminant mismatch"),
        ([1957], "missing or extraneous prime"),
        ([True, 19, 103], "invalid integer list"),
    ]:
        data["cases"][2]["factors"] = factors
        path.write_text(json.dumps(data), encoding="utf-8")
        with pytest.raises((ArithmeticError, ValueError), match=reason):
            GAP["verify"](path)


################################################################
def test_prime_witness(monkeypatch: pytest.MonkeyPatch) -> None:
    """The Lucas and prime-divisor checks must both run."""
    verify_primes = GAP["verify_primes"]
    verify_primes({"3": [2, [2]]}, {3})
    with pytest.raises(ValueError, match="invalid order"):
        verify_primes({"3": [True, [2]]}, {3})
    with pytest.raises(ValueError, match="invalid factorization"):
        verify_primes({"3": [2, [2, 2]]}, {3})
    with pytest.raises(ArithmeticError, match="Lucas order"):
        verify_primes({"3": [1, [2]]}, {3})
    monkeypatch.setitem(verify_primes.__globals__, "binary_power", lambda *_: 1)
    with pytest.raises(ArithmeticError, match="prime divisor order"):
        verify_primes({"3": [2, [2]]}, {3})
