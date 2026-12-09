"""Tests for the integer-only K4 method: exact factorials and the certificates."""

# --- Imports --- #
import dataclasses
import importlib.util
import json
import sys
from math import factorial
from pathlib import Path
from types import ModuleType

import pytest

# --- Configuration --- #
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPOSITORY_ROOT / "scripts/gamma/k4_integer.py"
MODULE_NAME = "k4_integer_under_test"

# -- Ranges: small enough for exact factorials, large enough to cross many powers -- #
DEFINITION_LAST_INDEX = 40
NEAREST_POWER_LAST_INDEX = 500
ENCLOSURE_LAST_INDEX = 300
EXTRA_BASES = (2, 3, 7, 10)
# A cutoff with two snapshots in each certificate (1000 and 10000); under a second.
CHEAP_CUTOFF = 10_000
CHEAP_HORIZONS = frozenset({1_000, 10_000})
# Six fractional bits make most enclosures too wide, so the exact path runs often.
COARSE_SCALE = 1 << 6


# --- Helpers --- #


################################################################
# The script is not a package module, so it is loaded by path. It is registered in
# sys.modules because dataclasses look their module up there.
def load_script() -> ModuleType:
    """Load scripts/gamma/k4_integer.py as a module."""
    specification = importlib.util.spec_from_file_location(MODULE_NAME, SCRIPT_PATH)
    assert specification is not None
    assert specification.loader is not None
    module = importlib.util.module_from_spec(specification)
    sys.modules[MODULE_NAME] = module
    specification.loader.exec_module(module)
    return module


k4 = load_script()


################################################################
def holds_by_definition(n: int, base: int, numerator: int, denominator: int) -> bool:
    """Try every exponent j >= 0 with base^j <= 2 * n!, as the definition reads."""
    value = factorial(n)
    power = 1
    while power <= 2 * value:
        if denominator * abs(power - value) <= numerator * value:
            return True
        power *= base
    return False


################################################################
def oracle_masks(last_index: int) -> list[int]:
    """Return the event masks from exact factorials and their two nearest powers.

    The lower power is found by repeated multiplication, not by the script's bisection.
    """
    masks = []
    value = 1
    lower_powers = [1 for _ in k4.BASES]
    for n in range(1, last_index + 1):
        value *= n
        mask = 0
        for position, base in enumerate(k4.BASES):
            while lower_powers[position] * base <= value:
                lower_powers[position] *= base
            power = lower_powers[position]
            for bit, (numerator, denominator) in enumerate(k4.TOLERANCES):
                near_lower = denominator * (value - power) <= numerator * value
                near_upper = denominator * (base * power - value) <= numerator * value
                if near_lower or near_upper:
                    mask |= 1 << (position * len(k4.TOLERANCES) + bit)
        masks.append(mask)
    return masks


# --- Exact oracles --- #


################################################################
def test_small_horizons_match_hand_computed_counts() -> None:
    """Check horizons 1 to 3 against counts worked out by hand.

    1! = 1 is a power of both bases. 2! = 2 is a power of 2 and at relative distance
    1/2 from 1 and 3. 3! = 6 is at relative distance 1/3 from 4 and 8, and 1/2 from 3.
    """
    result = k4.scan(3, frozenset({1, 2, 3}))
    first = result.horizons[1]
    assert first.marginal == (1,) * 16
    assert first.joint == (1,) * 8
    assert first.pair == (1,) * 8 + (0,) * 6 + (1, 1)
    second = result.horizons[2]
    assert second.pair == (1,) * 6 + (2, 2) + (0,) * 6 + (2, 2)
    third = result.horizons[3]
    assert third.marginal == (2,) * 6 + (3, 3) + (1,) * 6 + (3, 3)
    assert third.joint == (1,) * 6 + (3, 3)
    assert result.recomputations == ()


################################################################
def test_events_match_the_definition() -> None:
    """Compare every event with a search over all exponents, for small n."""
    masks = list(k4.event_masks(DEFINITION_LAST_INDEX, []))
    for n, mask in enumerate(masks, start=1):
        for position, base in enumerate(k4.BASES):
            for bit, (numerator, denominator) in enumerate(k4.TOLERANCES):
                expected = holds_by_definition(n, base, numerator, denominator)
                shift = position * len(k4.TOLERANCES) + bit
                assert bool((mask >> shift) & 1) == expected, (n, base, numerator)


################################################################
def test_masks_match_exact_nearest_powers() -> None:
    """Compare the whole mask stream with exact factorial arithmetic through 500."""
    recomputations: list[object] = []
    masks = list(k4.event_masks(NEAREST_POWER_LAST_INDEX, recomputations))
    assert masks == oracle_masks(NEAREST_POWER_LAST_INDEX)
    assert recomputations == []


################################################################
@pytest.mark.parametrize("base", EXTRA_BASES)
def test_enclosures_contain_the_exact_ratio(base: int) -> None:
    """Check lower <= n!/base^k * SCALE <= upper and 1 <= ratio < base."""
    value = 1
    power = 1
    stream = k4.enclosures(base, ENCLOSURE_LAST_INDEX, [])
    for n, enclosure in enumerate(stream, start=1):
        value *= n
        while power * base <= value:
            power *= base
        assert enclosure.lower * power <= value * k4.SCALE <= enclosure.upper * power
        assert enclosure.lower >= k4.SCALE
        assert enclosure.upper < base * k4.SCALE


# --- Boundaries and failure modes --- #


################################################################
@pytest.mark.parametrize(
    ("n", "base", "numerator", "denominator", "expected"),
    [
        (2, 2, 0, 1, True),  # 2! = 2^1, zero tolerance
        (3, 2, 0, 1, False),  # 6 is not a power of 2
        (3, 2, 1, 3, True),  # 8 - 6 = 6/3, closed endpoint
        (3, 2, 333_333, 1_000_000, False),  # just inside 1/3
        (4, 3, 1, 8, True),  # 27 - 24 = 24/8, closed endpoint
        (4, 3, 124_999, 1_000_000, False),  # just inside 1/8
        (6, 3, 1, 80, True),  # 729 - 720 = 720/80, closed endpoint
        (6, 3, 1, 81, False),  # just inside 1/80
        (5, 2, 1, 15, True),  # 128 - 120 = 120/15, closed endpoint
        (5, 2, 1, 16, False),  # just inside 1/15
    ],
)
def test_closed_endpoints(
    n: int, base: int, numerator: int, denominator: int, expected: bool
) -> None:
    """Equality at a window endpoint counts; a slightly smaller tolerance does not."""
    assert holds_by_definition(n, base, numerator, denominator) == expected
    assert k4.event(n, base, numerator, denominator, []) == expected


################################################################
def test_an_unsettled_endpoint_is_recomputed_exactly() -> None:
    """24/9 has no finite binary expansion, so the endpoint 1/8 needs exact integers."""
    recomputations: list[object] = []
    assert k4.event(4, 3, 1, 8, recomputations)
    assert recomputations == [k4.Recomputation(4, 3, k4.REASON_ENDPOINT)]


################################################################
def test_advance_reports_an_undetermined_exponent() -> None:
    """An enclosure that contains a power of the base is not renormalized."""
    straddling = k4.Enclosure(2 * k4.SCALE - 1, 2 * k4.SCALE + 1)
    assert k4.advance(straddling, 1, 2) is None
    exact_power = k4.Enclosure(k4.SCALE, k4.SCALE)
    assert k4.advance(exact_power, 2, 2) == exact_power
    assert k4.exact_enclosure(2, 2) == exact_power
    eight_thirds = k4.exact_enclosure(4, 3)
    assert eight_thirds.lower == 8 * k4.SCALE // 3
    assert eight_thirds.upper == eight_thirds.lower + 1


################################################################
def test_coarse_precision_falls_back_without_changing_any_event(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """With six fractional bits the answers stay exact and both fallbacks are used."""
    monkeypatch.setattr(k4, "SCALE", COARSE_SCALE)
    recomputations: list[object] = []
    masks = list(k4.event_masks(NEAREST_POWER_LAST_INDEX, recomputations))
    assert masks == oracle_masks(NEAREST_POWER_LAST_INDEX)
    reasons = {getattr(item, "reason", None) for item in recomputations}
    assert reasons == {k4.REASON_POWER, k4.REASON_ENDPOINT}


################################################################
def test_invalid_arguments_are_rejected() -> None:
    """Indices start at one and tolerances lie in [0, 1)."""
    with pytest.raises(ValueError, match="starting index"):
        k4.scan(0, frozenset())
    with pytest.raises(ValueError, match="tolerance"):
        k4.make_window(2, 1, 1)
    with pytest.raises(ValueError, match="n >= 1"):
        k4.event(0, 2, 1, 10, [])
    with pytest.raises(ValueError, match="exponent"):
        k4.integer_power(2, -1)


# --- Certificates --- #


################################################################
def test_scan_reproduces_the_committed_certificates_at_a_cheap_cutoff() -> None:
    """Counts and stream digests at 1000 and 10000 equal both committed files."""
    certificates = k4.load_certificates(k4.COUNTS_CERTIFICATE, k4.PAIRS_CERTIFICATE)
    horizons = k4.certificate_horizons(certificates, CHEAP_CUTOFF)
    assert horizons == CHEAP_HORIZONS
    result = k4.scan(CHEAP_CUTOFF, horizons)
    assert k4.differences(result, certificates) == []
    assert result.recomputations == ()
    # The comparison must notice a wrong count and a wrong digest.
    wrong_count = dataclasses.replace(
        certificates.counts[0], joint=(0, *certificates.counts[0].joint[1:])
    )
    wrong_digest = dataclasses.replace(certificates.pairs[0], digests=("0", "0"))
    altered = dataclasses.replace(
        certificates,
        counts=(wrong_count, *certificates.counts[1:]),
        pairs=(wrong_digest, *certificates.pairs[1:]),
    )
    assert k4.differences(result, altered) == [
        f"counts differ at n <= {wrong_count.index}",
        f"pair stream differs at n <= {wrong_digest.index}",
    ]


################################################################
def test_a_horizon_that_was_not_scanned_is_reported() -> None:
    """A certificate horizon inside the range but missing from the scan is a finding."""
    certificates = k4.load_certificates(k4.COUNTS_CERTIFICATE, k4.PAIRS_CERTIFICATE)
    result = k4.scan(1_000, frozenset())
    assert k4.differences(result, certificates) == [
        "horizon 1000 was not scanned",
        "horizon 1000 was not scanned",
    ]


################################################################
def test_malformed_certificates_are_rejected(tmp_path: Path) -> None:
    """A missing field, another problem definition or broken JSON stops the run."""
    good_pairs = k4.PAIRS_CERTIFICATE
    missing = tmp_path / "missing.json"
    missing.write_text(json.dumps({"bases": [2, 3]}), encoding="utf-8")
    with pytest.raises(k4.CertificateError, match="tolerances"):
        k4.load_certificates(missing, good_pairs)
    other_bases = tmp_path / "other.json"
    other_bases.write_text(
        json.dumps({"bases": [2, 5], "tolerances": []}), encoding="utf-8"
    )
    with pytest.raises(k4.CertificateError, match="other bases"):
        k4.load_certificates(other_bases, good_pairs)
    broken = tmp_path / "broken.json"
    broken.write_text("{", encoding="utf-8")
    with pytest.raises(k4.CertificateError, match="cannot read"):
        k4.load_certificates(broken, good_pairs)
    with pytest.raises(k4.CertificateError, match="cannot read"):
        k4.load_certificates(tmp_path / "absent.json", good_pairs)
