"""Test the strict endpoints, mixed prefixes, evidence and independent square scan."""

# --- Imports --- #
import json
import runpy
import sys
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import ceil, factorial, isqrt
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import zero_runs as runs
finally:
    sys.path.pop(0)

# --- Configuration --- #
LIFT_LIMIT = 31
SQUARE_MAXIMA = "213 256 259 260 267 269 274 276 278 285 286 287"
SMALL_TWIN_ROOT = 5_167_791_316_324_212_300_840_960_000_001

# -- Bounds in thousandths for the positive-density comparison -- #
ODD_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29)
WEIGHT_BOUNDS = (550, 403, 325, 240, 214, 178, 164, 143, 121)
PAIR_BOUNDS = (953, 875, 790, 764, 728, 714, 693, 728)
DENSITY_ROWS = ((693, 8224, 6), (688, 8744, 8), (683, 9263, 16))

# --- Independent finite checks --- #


################################################################
def literal_levels() -> dict[int, list[int]]:
    """Lift every square residue by trying each factorial digit."""
    levels = {2: [1]}
    power = 2
    for j in range(3, LIFT_LIMIT + 1):
        next_roots = []
        for r in levels[j - 1]:
            for digit in range(j):
                candidate = r + digit * power
                if (candidate**2 - 1) % (j * power) == 0:
                    next_roots.append(candidate)
        levels[j] = next_roots
        power *= j
    return levels


################################################################
def test_complete_small_levels() -> None:
    """Check all dyadic lifts, both reflections and the excluded pair."""
    for j, roots in literal_levels().items():
        if j < runs.FIRST_LEVEL:
            continue
        modulus = factorial(j) // 2
        half = set(runs.residues(1, runs.shifts(j), modulus))
        half.update({modulus - r for r in half})
        full = half | {r + modulus for r in half}
        assert sorted(full) == sorted(roots)
        assert runs.least_square(j) == sorted(roots)[1]


################################################################
def test_strict_targets() -> None:
    """Check every small false path directly at the literal start level."""
    levels = literal_levels()
    profile: runs.Profile = json.loads((runs.EVIDENCE / runs.PROFILE_FILE).read_bytes())
    rows = runs.translate(profile["death_delays_4_to_290"][: LIFT_LIMIT - 3])
    for row in rows:
        last = row.start - 1
        for root in levels[row.start]:
            product = root**2 - 1
            if product == 0 or product >= factorial(row.target):
                continue
            j = row.start
            while product % factorial(j + 1) == 0:
                j += 1
            last = max(last, j)
        assert row.square == last - row.start + 1
    assert rows[0] == runs.Lifetime(4, 3, 4, 0, 0)
    assert rows[3] == runs.Lifetime(7, 5, 6, 0, 1)
    assert rows[5] == runs.Lifetime(9, 6, 7, 2, 3)


################################################################
def test_rebuild_boundaries() -> None:
    """Force changed digest, changed delays, missing minima and a bad root."""
    pronic = {}
    for j, roots in literal_levels().items():
        if j >= runs.FIRST_LEVEL:
            pronic[str(j)] = str((sorted(roots)[1] - 1) // 2)
    raw = json.dumps(pronic, sort_keys=True, separators=(",", ":")).encode()
    digest = sha256(raw).hexdigest()
    rows = runs.translate("011022")
    runs.rebuild(rows, digest, LIFT_LIMIT)
    with pytest.raises(ArithmeticError, match="digest"):
        runs.rebuild(rows, "", LIFT_LIMIT)
    with pytest.raises(ArithmeticError, match="profiles"):
        runs.rebuild(runs.translate("011023"), digest, LIFT_LIMIT)
    with pytest.raises(ArithmeticError, match="Insufficient"):
        runs.direct([0, 0, 0, 5], 5)
    with pytest.raises(ValueError, match="outside"):
        runs.least_square(runs.LAST_LEVEL + 1)
    with (
        patch.object(runs, "residues", return_value=[0, 2]),
        pytest.raises(ArithmeticError, match="Bad square"),
    ):
        runs.least_square(4)


# --- Global and mixed prefixes --- #


################################################################
def test_threshold_and_multiplicity_are_sharp() -> None:
    """Check the exceptional k and the two roots over one mixed prefix."""
    r = 4860 * factorial(16) - 1
    assert 8 * factorial(3) == 3 * 16
    assert 1 < r < factorial(19)
    assert r**2 - 1 == 4_249_982_181_274_551 * factorial(20)
    assert factorial(32) > factorial(19) ** 2
    assert factorial(31) < r**2 - 1
    lower = 420 * factorial(10) + 1
    assert 5 * factorial(3) == 3 * 10
    assert lower**2 - 1 == 26_645_035 * factorial(14)
    assert factorial(12) <= lower < isqrt(factorial(20) + 1) < factorial(13)
    assert 71 % factorial(4) == factorial(4) - 1
    assert factorial(5) > 71
    assert 7 * factorial(6) == 71**2 - 1
    small = SMALL_TWIN_ROOT
    large = small + 810 * factorial(28)
    assert 1 < small < large < factorial(30)
    assert small**2 - 1 == 3_247_791_694_843_350_945_801_676_959 * factorial(31)
    assert large**2 - 1 == 7_730_688_089_514_297_848_624_671_888_305 * factorial(31)
    assert (small % 29, small % 31, large % 29, large % 31) == (28, 1, 1, 30)
    assert small % factorial(28) not in {1, factorial(28) - 1}
    assert large - small == factorial(30) * 27 // 29


################################################################
def test_mixed_prefixes() -> None:
    """Check the distance and sum alternatives on all small short-root pairs."""
    for j, roots in literal_levels().items():
        if j < 9:
            continue
        limit = factorial(j - 1)
        for t in range(1, 4):
            k = j - t - 1
            if k < 5 or 3 * k < 5 * factorial(t):
                continue
            prefix = factorial(k)
            groups: dict[int, list[int]] = {}
            for r in roots:
                if r < limit:
                    key = min(r % prefix, -r % prefix)
                    groups.setdefault(key, []).append(r)
            exceptions = {
                (10, 3): 420 * factorial(10) + 1,
                (16, 3): 4860 * factorial(16) - 1,
            }
            expected = [1]
            if (k, t) in exceptions:
                expected.append(exceptions[k, t])
            assert sorted(groups[1]) == expected
            if 3 * k <= 8 * factorial(t):
                continue
            for group in groups.values():
                assert len(group) <= 2
                if len(group) == 2:
                    small, large = sorted(group)
                    if small % prefix == large % prefix:
                        assert (large - small) * (j - 2) == limit * (j - 4)
                    else:
                        assert (large + small) * (j - 2) in {limit * j, limit * (j - 4)}


# --- Rational checks of the positive-density estimates --- #


################################################################
def test_logarithms() -> None:
    """Compare exponential lower polynomials with an independent log series."""
    for prime, limit in zip(ODD_PRIMES, WEIGHT_BOUNDS, strict=True):
        bound = Fraction((prime - 1) * limit, 1000)
        assert sum(bound**j / factorial(j) for j in range(9)) > prime

        # The series for log p uses z = (p-1)/(p+1), with a geometric tail.
        z = Fraction(prime - 1, prime + 1)
        partial = sum(2 * z**j / j for j in range(1, 201, 2))
        tail = 2 * z**201 / (201 * (1 - z**2))
        assert partial + tail < bound
    lower = sum(Fraction(2, j * 3**j) for j in (1, 3, 5))
    assert lower == Fraction(842, 1215)
    assert lower > Fraction(693, 1000)
    threshold = Fraction(693, 1000)
    remainder = threshold**9 / (factorial(9) * (1 - threshold / 10))
    assert sum(threshold**j / factorial(j) for j in range(9)) + remainder < 2


################################################################
def test_positive_densities() -> None:
    """Check all allowed pairs, rounded totals and the exact rational bounds."""
    sums = [x + y for x, y in combinations(WEIGHT_BOUNDS, 2) if x + y >= 683]
    assert tuple(sums) == PAIR_BOUNDS
    for lower, units, denominator in DENSITY_ROWS:
        terms = [1 - Fraction(lower, total) for total in sums]
        assert ceil(sum(terms) * 10_000) <= units
        assert sum(ceil(term * 10_000) for term in terms) == units
        assert (
            sum((10_000 * (total - lower) + total - 1) // total for total in sums)
            == units
        )
        assert Fraction(units, 10_000) < 1 - Fraction(1, denominator)


# --- Evidence and output --- #


################################################################
def test_intervals_and_failures() -> None:
    """Reject the constant root, absent intervals and unsuitable last transitions."""
    with pytest.raises(ValueError, match="nontrivial"):
        runs.from_square(1)
    with pytest.raises(ValueError, match="positive"):
        runs.from_pronic(0)
    with pytest.raises(ValueError, match="no false"):
        runs.from_square(25)
    with pytest.raises(ValueError, match="no false"):
        runs.from_pronic(12)
    with pytest.raises(ArithmeticError, match="linear"):
        runs.from_pronic(2)
    with pytest.raises(ValueError, match="base"):
        runs.pronic_root(4, [1])
    with pytest.raises(ValueError, match="digest"):
        runs.pinned_file(runs.PROFILE_FILE, "wrong")


################################################################
def test_reconstruction() -> None:
    """Check both CRT constructions, the record anchors and failed comparisons."""
    boundary: runs.Boundary = json.loads(
        (runs.EVIDENCE / runs.BOUNDARY_FILE).read_bytes()
    )
    profile: runs.Profile = json.loads((runs.EVIDENCE / runs.PROFILE_FILE).read_bytes())
    eight: runs.Eight = json.loads((runs.EVIDENCE / runs.EIGHT_FILE).read_bytes())
    assert runs.certificates(boundary, profile, eight) == [
        runs.Witness(84, 138, 145, 1, 34, (17,)),
        runs.Witness(127, 213, 222, 0, 34, (17, 81)),
        runs.Witness(850, 1527, 1541, 1, 187, (332,)),
    ]
    assert runs.least_square(84) == 2 * int(boundary["moduli"][-1]["least_root"]) + 1
    assert runs.least_square(127) == 2 * int(profile["witness_213"]["x"]) + 1
    delays = profile["death_delays_4_to_290"]
    first = [runs.FIRST_TARGET + delays.index(str(i)) for i in range(1, 7)]
    assert first == [5, 8, 21, 25, 138, 213]
    chosen = eight["chosen_primes"]
    assert len(chosen) == len(set(chosen)) == 75
    for prime in chosen:
        assert 2 <= prime <= runs.WITNESS_LEVEL
        assert all(prime % d for d in range(2, isqrt(prime) + 1))
    assert factorial(842) ** 2 <= factorial(1527) + 1 < factorial(843) ** 2
    assert factorial(842) ** 2 < 4 * factorial(1527) <= factorial(843) ** 2
    with (
        patch.object(runs, "from_square", return_value=None),
        pytest.raises(ArithmeticError, match="witness checks"),
    ):
        runs.certificates(boundary, profile, eight)
    eight["root_sha256"] = ""
    with pytest.raises(ArithmeticError, match="reconstructions"):
        runs.certificates(boundary, profile, eight)


################################################################
def test_entry_point(capsys: pytest.CaptureFixture[str]) -> None:
    """Verify both CLI paths without repeating the full scan in fast tests."""
    with patch.object(sys, "argv", [runs.__file__]):
        runpy.run_path(runs.__file__, run_name="__main__")
    output = capsys.readouterr().out
    assert "Targets 4 290\nShifted anchors 46\n" in output
    assert "Pronic counts 3 10 40 71 74 81 8\n" in output
    assert "Square counts 1 8 33 71 72 90 12\n" in output
    assert f"Square maxima {SQUARE_MAXIMA}\n" in output
    assert "9 6 7 2 3\n25 16 16 4 4\n138 80 80 5 5\n213 122 122 6 6\n" in output
    with (
        patch.object(sys, "argv", [runs.__file__, "--rebuild"]),
        patch.object(runs, "rebuild") as scan,
    ):
        runs.main()
        scan.assert_called_once()
    assert capsys.readouterr().out == output
