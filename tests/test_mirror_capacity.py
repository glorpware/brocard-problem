"""Check both signs of the mirror cubic and the two capacity certificates."""

# --- Imports --- #
import sys
from hashlib import sha256
from math import factorial
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import mirror_capacity as mirror
finally:
    sys.path.pop(0)

# --- Configuration --- #
SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
TINY_INPUT = b"6\n7\n10\n"
TINY_ROWS = b"1,5,4\n2,5,3\n3,5,2\n6,7,1\n7,11,4\n10,11,1\n"


# --- Independent integer checks --- #


################################################################
def exact_capacity(n: int) -> int:
    """Strip the full blocks from the actual integer 4 n!, with no sieve."""
    remaining = 4 * factorial(n)
    capacity = 1
    for divisor in range(2, n + 1):
        block = 1
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            block *= divisor
            exponent += 1
        if divisor < 5 or exponent % 2:
            capacity *= block
    assert remaining == 1
    return capacity


################################################################
def test_capacity_bounds_against_integers() -> None:
    """Check rounding direction, dyadic equality and removal of the square at five."""
    indices = list(range(2, 32))
    factors = mirror.largest_factors(indices[-1])
    assert [i for i in indices if factors[i] == i] == list(SMALL_PRIMES)
    assert [i for i in indices if mirror.trial_prime(i)] == list(SMALL_PRIMES)
    assert exact_capacity(9) == 4 * factorial(9)
    assert exact_capacity(10) == 4 * factorial(10) // 25
    updates = mirror.update_margins(indices, factors)
    for n in indices:
        target = 4 * factorial(n)
        cube = exact_capacity(n) ** 3
        direct = mirror.legendre_margin(n, list(SMALL_PRIMES))
        for scale, margin in ((4, direct), (32, updates[n])):
            assert margin >= 0
            lower = target**scale << margin
            assert lower <= cube**scale
            if n == 2:
                assert lower == cube**scale


################################################################
def test_frobenius_with_repeated_and_split_factors() -> None:
    """A cubic has no prime-field root exactly when it is irreducible."""
    for p in SMALL_PRIMES:
        attained = {(z**3 - 3 * z**2) % p for z in range(p)}
        for c in range(p):
            assert mirror.irreducible(p, c) == (c not in attained)


################################################################
def test_even_index_sign_and_boundary() -> None:
    """At n=10 the archived witness 11 fails for the positive sign, since z=-1."""
    assert 4 * factorial(10) % 11 == (-1) ** 2 * (-1 - 3) % 11
    rows = mirror.audit([2, 9, 10])
    assert [(r.positive, r.negative) for r in rows] == [(11, 5), (11, 17), (17, 11)]
    mirror.match_legacy(rows, {2: 5, 10: 11})
    with pytest.raises(ArithmeticError, match=r"A8\.80 prime mismatch"):
        mirror.match_legacy(rows, {10: 17})


################################################################
def test_real_root_and_no_early_witness() -> None:
    """At 1! the minus cubic has the integral root -1, so neither method may pass."""
    assert -4 * factorial(1) == (-1) ** 2 * (-1 - 3)
    with pytest.raises(ArithmeticError, match="no substitution"):
        mirror.by_substitution(1, -1, 30)
    with pytest.raises(ArithmeticError, match="no Frobenius"):
        mirror.by_frobenius(1, -1, 30, mirror.largest_factors(31))
    with pytest.raises(ArithmeticError, match="no substitution"):
        mirror.audit([10], window=6)


# --- Data integrity and agreement --- #


################################################################
@pytest.mark.parametrize("indices", [[], [1], [6, 6], [7, 6]])
def test_invalid_indices(indices: list[int]) -> None:
    """A corrupted range must not silently change the set of checked indices."""
    with pytest.raises(ValueError, match="increasing indices"):
        mirror.audit(indices)


################################################################
def test_comparison_refuses_one_sided_success() -> None:
    """Force an inadequate margin or a different prime on just one side."""
    with pytest.raises(ValueError, match="positive prime window"):
        mirror.audit([2], window=0)
    with (
        patch.object(mirror, "legendre_margin", return_value=-1),
        pytest.raises(ArithmeticError, match="insufficient capacity"),
    ):
        mirror.audit([2])
    with (
        patch.object(mirror, "update_margins", return_value={2: -1}),
        pytest.raises(ArithmeticError, match="insufficient capacity"),
    ):
        mirror.audit([2])
    with (
        patch.object(mirror, "by_frobenius", return_value=13),
        pytest.raises(ArithmeticError, match="witness mismatch"),
    ):
        mirror.audit([2])


################################################################
def test_untrusted_or_inconsistent_archive() -> None:
    """Changing even one byte or reassigning a witness to an index is fatal."""
    with (
        patch.object(Path, "read_bytes", return_value=TINY_INPUT + b"\n"),
        pytest.raises(ValueError, match="SHA-256 mismatch"),
    ):
        mirror.checked_contents(Path("input"), sha256(TINY_INPUT).hexdigest())
    damaged = TINY_ROWS.replace(b"10,11,1", b"10,11,3")
    with (
        patch.object(
            mirror, "checked_contents", side_effect=[b"", TINY_INPUT, damaged]
        ),
        pytest.raises(ValueError, match=r"inconsistent A8\.80 residual"),
    ):
        mirror.read_screen(Path())


################################################################
def test_report_rechecks_both_signs(capsys: pytest.CaptureFixture[str]) -> None:
    """Use a short subset of the archived table, including an even survivor."""
    source = b"test producer"
    with (
        patch.object(Path, "read_bytes", side_effect=[source, TINY_INPUT, TINY_ROWS]),
        patch.object(mirror, "PRODUCER_SHA256", sha256(source).hexdigest()),
        patch.object(mirror, "SURVIVORS_SHA256", sha256(TINY_INPUT).hexdigest()),
        patch.object(mirror, "RESIDUALS_SHA256", sha256(TINY_ROWS).hexdigest()),
        patch.object(sys, "argv", ["mirror_capacity.py", "--root", "."]),
    ):
        mirror.main()
    report = capsys.readouterr().out
    assert "rechecked 9, A8.80 primes matched 5" in report
    assert "survivors with n >= 9: 1 including 1 even" in report
    assert "minus largest gap, n, p (21, 8, 29)" in report
    assert sha256(b"10,17\n").hexdigest() in report
