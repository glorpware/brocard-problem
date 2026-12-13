"""Independent comparisons and false-certificate controls for B3.79."""

import json
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "variants"))
try:
    import wilson_density_certificate as primary
    import wilson_density_certificate_independent as independent
finally:
    sys.path.pop(0)


class CertificateTests(unittest.TestCase):
    """Test proof-relevant arithmetic and reject unsupported stronger claims."""

    def setUp(self) -> None:
        """Load the exact committed inputs."""
        path = ROOT / "docs/data/wilson-smooth-density-parameters.json"
        self.profiles = json.loads(path.read_text(encoding="utf-8"))["profiles"]

    def test_independent_derivations_agree(self) -> None:
        """Different series and algebraic expressions enclose the same gaps."""
        for profile in self.profiles:
            with self.subTest(profile=profile["name"]):
                result = primary.evaluate_profile(profile)
                oracle = independent.check_profile(
                    profile["name"],
                    Q(profile["rho"]),
                    Q(profile["lambda"]),
                    Q(profile["b"]),
                    Q(profile["required_margin"]),
                )
                self.assertTrue(result["passed"])
                self.assertTrue(oracle["passed"])
                first = result["gap"]
                second = oracle["lower_minus_upper"]
                self.assertIsInstance(second, dict)
                assert isinstance(second, dict)
                self.assertLessEqual(
                    max(Q(first["lower"]), Q(second["lower"])),
                    min(Q(first["upper"]), Q(second["upper"])),
                )

    def test_log_bounds_against_convex_quadrature(self) -> None:
        """Integral bounds for 1/x independently contain the series intervals."""
        for value in (Q(2), Q(171, 100), Q(413, 250)):
            with self.subTest(value=value):
                panels = 64
                h = (value - 1) / panels
                lower = h * sum(
                    (1 / (1 + (Q(i) + Q(1, 2)) * h) for i in range(panels)),
                    Q(0),
                )
                upper = h * (
                    (1 + 1 / value) / 2
                    + sum((1 / (1 + i * h) for i in range(1, panels)), Q(0))
                )
                result = primary.log_bounds(value)
                self.assertLess(lower, result.lo)
                self.assertLess(result.hi, upper)

    def test_unsupported_smaller_densities_fail(self) -> None:
        """The checker must reject tempting but unproved improvements."""
        for profile, density in zip(self.profiles, ("53/125", "11/25"), strict=True):
            altered = dict(profile, rho=density)
            result = primary.evaluate_profile(altered)
            self.assertFalse(result["passed"])
            self.assertLess(Q(result["gap"]["upper"]), 0)

    def test_nonconsecutive_filter_cannot_be_used_without_spacing(self) -> None:
        """The unrestricted theorem requires the zero filter."""
        altered = dict(self.profiles[0], selection="unrestricted")
        with self.assertRaisesRegex(ValueError, "requires lambda = 0"):
            primary.evaluate_profile(altered)

    def test_inflated_margin_fails(self) -> None:
        """Positive arithmetic cannot certify a larger claimed slack."""
        for profile in self.profiles:
            altered = dict(profile, required_margin="1/10000")
            self.assertFalse(primary.evaluate_profile(altered)["passed"])

    def test_invalid_logarithms_and_series_lengths_fail(self) -> None:
        """Reject logarithms outside their domain and empty series."""
        for value, terms in ((Q(0), 20), (Q(-1), 20), (Q(2), 0)):
            with self.assertRaises(ValueError):
                primary.log_bounds(value, terms)

    def test_interval_division_excludes_zero(self) -> None:
        """A singular denominator must not create a spurious certificate."""
        with self.assertRaisesRegex(ValueError, "contains zero"):
            _ = primary.Interval.point(1) / primary.Interval(Q(-1), Q(1))


if __name__ == "__main__":
    unittest.main()
