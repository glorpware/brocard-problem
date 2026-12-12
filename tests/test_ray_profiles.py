"""Exercise the absolute ray counts and their failure conditions."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/ray_profiles.py"
RAYS = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_doubled_profile() -> None:
    """Check all four local labels for the square upper neighbor 36."""
    field = RAYS["find_generator"](140)
    steps = RAYS["two_steps"](RAYS["reduced_states"](140))
    assert field.trace == 12
    assert RAYS["principal_support"](field) == 14
    assert RAYS["full_exponent"](field, 5040) == 2
    assert RAYS["lattice_classes"](field)[0] == 4
    for modulus, rays, power in ((4, 8, 2), (3, 8, 2), (5, 16, 0), (7, 12, 1)):
        assert RAYS["ray_cycles"](140, steps, modulus)[0] == rays
        order = RAYS["residue_order"](field, modulus)
        assert RAYS["two_adic"](order) == power
    assert RAYS["check_claims"](7, field, {2: 2, 3: 2, 5: 0, 7: 1}) == 1


################################################################
def test_signed_level_matters() -> None:
    """A projective return would conflate the two ramified signs."""
    field = RAYS["find_generator"](140)
    with pytest.raises(ArithmeticError, match="wrong trace factor"):
        RAYS["check_tower"](field, 7, {3: 2, 5: 0, 7: 0}, 2)


################################################################
def test_wrong_count_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    """Corrupt one order and require rejection before any square conclusions."""
    main = RAYS["main"]
    monkeypatch.setitem(main.__globals__, "residue_order", lambda *_: 0)
    with pytest.raises(ArithmeticError, match="ray counts disagree"):
        main()


################################################################
def test_exhausted_cap(monkeypatch: pytest.MonkeyPatch) -> None:
    """A short norm search cannot certify a nonexistent generator."""
    generator = RAYS["find_generator"]
    monkeypatch.setitem(generator.__globals__, "MAX_COEFFICIENT", 0)
    with pytest.raises(ArithmeticError, match="coefficient cap"):
        generator(140)
