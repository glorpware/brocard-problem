import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
Claim A10.53: the explicit scalar cutoff for the degree-at-most-eight
Chebotarev bound used in the conditional classification of signed shifts.

This file proves only the displayed real-variable inequality. The analytic
Chebotarev theorem, GRH and the number-field argument are not formalized here.
-/

namespace Brocard.Chebotarev

/-- Above 262144, the uniform multiquadratic witness bound is smaller
than its argument. -/
theorem quadratic_gap_cutoff {x : ℝ} (hx : 262144 ≤ x) :
    (32 * Real.log x + 84) ^ 2 < x := by
  have hx0 : 0 < x := by linarith
  have hs0 : 0 < Real.sqrt x := Real.sqrt_pos.2 hx0
  have hsq : (Real.sqrt x) ^ 2 = x := Real.sq_sqrt (le_of_lt hx0)
  have hs : 512 ≤ Real.sqrt x := by nlinarith
  have hlog512 : Real.log (512 : ℝ) = 9 * Real.log 2 := by
    calc
      Real.log (512 : ℝ) = Real.log ((2 : ℝ) ^ 9) := by norm_num
      _ = 9 * Real.log 2 := by rw [Real.log_pow]; norm_num
  have htan := Real.log_le_sub_one_of_pos
    (div_pos hs0 (by norm_num : (0 : ℝ) < 512))
  rw [Real.log_div (ne_of_gt hs0) (by norm_num), hlog512,
    Real.log_sqrt (le_of_lt hx0)] at htan
  have hlogx : 0 ≤ Real.log x := Real.log_nonneg (by linarith)
  have hleft : 0 ≤ 32 * Real.log x + 84 := by positivity
  have hupper : 32 * Real.log x + 84 < Real.sqrt x := by
    linarith [Real.log_two_lt_d9]
  calc
    (32 * Real.log x + 84) ^ 2 < (Real.sqrt x) ^ 2 :=
      (sq_lt_sq₀ hleft (le_of_lt hs0)).2 hupper
    _ = x := hsq

end Brocard.Chebotarev
