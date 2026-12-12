"""Independent oracles and fault injections for the dyadic Laurent checks."""

# --- Imports --- #
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "variants"))
try:
    import dyadic_laurent_check as check
    import h3_laurent_certificates as laurent
finally:
    sys.path.pop(0)


# --- Exact coefficients and tails --- #


################################################################
def test_base_case_and_negative_shifts() -> None:
    """Use X(X+1)(X+2)(X+3) = (X^2+3X+1)^2 - 1 and its translate."""
    assert check.check_series((0, 1, 2, 3))[:5] == [1, 3, 1, 0, Q(-1, 2)]
    assert check.check_series((0, -1, -2, -3))[:5] == [1, -3, 1, 0, Q(-1, 2)]


################################################################
@pytest.mark.parametrize(
    ("shifts", "message"),
    [
        ((), "positive multiple of four"),
        ((0, 1, 2, 3, 4, 5), "positive multiple of four"),
        ((0, True, 2, 3), "noninteger shift"),
        ((0, 1, 2, 4), "uneven residues"),
        ((*range(11), 0), "uneven residues"),
    ],
)
def test_invalid_lists(shifts: tuple[int, ...], message: str) -> None:
    """A full set of residues with unequal multiplicities is also inadmissible."""
    with pytest.raises(ValueError, match=message):
        check.check_series(shifts)


################################################################
def test_minimum_away_from_one() -> None:
    """At h=29 the first three costs are 1,3,0 and later costs are at least 1."""
    assert check.tail_minimum(3, 29, 0) == (0, 3)
    with pytest.raises(ValueError, match="invalid tail parameters"):
        check.tail_minimum(2, 29, 0)


################################################################
def test_equality_outside_tail() -> None:
    """The first equality at q=4 is invisible to a prefix of three terms."""
    series = check.check_series(tuple(range(8)))
    params = check.parameters(8)
    check.check_tails(series[5:8], *params)
    check.check_tails(series[5:9], *params)
    with pytest.raises(ValueError, match="first equality"):
        check.check_tails([Q(0), Q(0), Q(8)], *params)
    with pytest.raises(ValueError, match="first equality"):
        check.check_tails([Q(0)] * 4, *params)


################################################################
def test_corrupt_tail() -> None:
    """At k=8 the first valuation three must occur at q=4."""
    with pytest.raises(ValueError, match="first equality"):
        check.check_tails([Q(0), Q(0), Q(8), Q(0)], 3, 1, 2)
    with pytest.raises(ValueError, match="nonintegral"):
        check.check_tails([Q(0), Q(0), Q(0), Q(4)], 3, 1, 2)


# --- Local roots and gaps --- #


################################################################
def test_coherent_roots() -> None:
    """Enumerate roots one bit further to reject spurious top-bit choices."""
    for bits in range(2, 8):
        modulus = 1 << bits
        for product in range(0, 2 * modulus, 8):
            roots = [
                y
                for y in range(1, modulus, 4)
                if (y * y - 1 - product) % (2 * modulus) == 0
            ]
            assert roots == [check.local_root(product, bits)]
    with pytest.raises(ValueError, match="invalid local"):
        check.local_root(4, 8)


################################################################
def test_gap_with_wrong_linear_term() -> None:
    """The constant 4 alone has the right valuation but loses gap bits at k=8."""
    with pytest.raises(ValueError, match="incomplete gap image"):
        check.check_isometry(8, [4])


# --- Certificate and combined replay --- #


################################################################
def test_wrong_correction() -> None:
    """Corrupt H after reconstruction to isolate the divisibility check."""
    rows = laurent.read_certificate_inputs(check.DATA / "h3-laurent-input-01.json")
    (q,) = [row["q"] for row in rows if row["k"] == 48]
    data = laurent.certify(48, 820_474, q, "A")
    data["H"][1] += 1
    with pytest.raises(ValueError, match=r"wrong H\+C modulus"):
        check.check_congruences(data)


################################################################
@pytest.mark.parametrize(
    ("cutoff", "message"),
    [(820_473, "shifted positivity failed"), (820_475, "bad predecessor")],
)
def test_cutoff_off_by_one(
    monkeypatch: pytest.MonkeyPatch, cutoff: int, message: str
) -> None:
    """Moving the cutoff either way fails a different strict inequality."""
    monkeypatch.setattr(check, "CUTOFF", cutoff)
    with pytest.raises(ValueError, match=message):
        check.verify_certificate(check.DATA)


################################################################
@pytest.mark.parametrize(
    ("summary", "message"),
    [
        ({}, "invalid verification summary"),
        ([], "missing or duplicate"),
        ([{"k": 48, "A": 1_000_000, "degree": 4.0}], "inconsistent summary"),
        (
            [{"k": 48, "A": 1_000_000, "degree": 4, "algebra_sha256": "0" * 64}],
            "digest mismatch",
        ),
    ],
)
def test_bad_summary(tmp_path: Path, summary: object, message: str) -> None:
    """Corrupt references must not silently disable the retained digest check."""
    filename = "h3-laurent-input-01.json"
    (tmp_path / filename).symlink_to(check.DATA / filename)
    reference = tmp_path / "h3-laurent-verification-summary.json"
    reference.write_text(json.dumps(summary), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        check.verify_certificate(tmp_path)


################################################################
def test_retained_certificate_and_controls(capsys: pytest.CaptureFixture[str]) -> None:
    """Replay the stated range and pin the original H3.43 algebra digest."""
    check.main()
    report = capsys.readouterr().out
    assert "16e5f0b54fc3b0374c5bb4ac31d3a388f5d94ff1ee4aa140d2ee508b3d4b6579" in report
    assert "k=48 A=820474 positive counts=(5, 17, 15, 17)" in report
    assert "k=56 v2(s_28)=10, v2(s_32)=9" in report
