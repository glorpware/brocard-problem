"""Regression checks for the finite joint shift/gcd identities."""

import runpy
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

script = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/side/factorial_gcd_joint.py")
)


def test_even_central_exception() -> None:
    """The special center changes both the mean and the covariance at a=2."""
    assert script["local"](2, False) == (Q(8, 3), Q(1, 3), Q(2, 9), -Q(8, 9))
    assert script["local"](2, True) == (Q(8, 3), Q(2, 3), Q(8, 9), -Q(16, 9))


def test_local_identities() -> None:
    """Exact direct finite sums agree in both parity modes."""
    assert script["check_local"](100) == 200


def test_exact_joint_ratios_and_moments() -> None:
    """At 6! both primitive parity branches occur; every ratio is checked."""
    assert script["check_pairs"](6, sha256()) == (9, 4)
    assert script["check_pairs"](12, sha256()) == (324, 30)
