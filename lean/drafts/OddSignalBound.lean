import Mathlib

/-!
Claims B8.156 and E3.156. The odd valuation test at density
1/2048, with the dyadic coordinate included, gives a squared
projection greater than two. The two dyadic classes then cost
strictly less than 1/(6ρ) in the count coefficient.

Uncompiled draft. The first input is (4) evaluated at 64.
Mathlib supplies the logarithm bound. A direct harmonic sum
replaces the trapezoid estimate of the manuscript.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

set_option maxHeartbeats 1000000 in
theorem odd_signal_bound {Q : ℝ}
    (h : (harmonic 64 : ℝ) / 4 + 64 / (2 * 65) - 64 ^ 2 / (8 * 65 ^ 2) - 1 / 4 ≤ Q) :
    2 < Q + Real.log 2 := by
  have hh : (47438 : ℚ) / 10000 < harmonic 64 := by
    unfold harmonic
    simp_rw [Finset.sum_range_succ]
    norm_num
  have hh' : (47438 : ℝ) / 10000 < (harmonic 64 : ℝ) := by exact_mod_cast hh
  linarith only [h, hh', Real.log_two_gt_d9]

theorem two_dyadic_classes {Q ρ : ℝ} (h : 2 < Q + Real.log 2) (hρ : 0 < ρ) :
    2 / (3 * ρ * (Q + Real.log 2) ^ 2) < 1 / (6 * ρ) := by
  have hsq : 4 < (Q + Real.log 2) ^ 2 := by
    nlinarith only [h, sq_nonneg (Q + Real.log 2 - 2)]
  have hpos : 0 < (Q + Real.log 2) ^ 2 := by linarith only [hsq]
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  linarith only [mul_lt_mul_of_pos_left hsq hρ]

end Brocard.Draft.Support
