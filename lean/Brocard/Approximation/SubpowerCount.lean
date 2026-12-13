import Brocard.Analytic.RealBrownCount

/-!
Claim D3.1. The count of Brown indices is O(X^(1/2)), with 1/2
strictly below 12√2 − 16. In fact it is little-o of every fixed positive
power, by the cubic logarithmic bound. This deduction uses no Padé estimates.
-/

namespace Brocard.Approximation

open Brocard.Analytic Asymptotics Filter

/-- Absorb the additive one after the logarithm exceeds one. -/
theorem brown_count_log_cube : brownCount =O[atTop] (fun X : ℝ => Real.log X ^ 3) := by
  apply brown_count_isBigO.trans
  apply IsBigO.of_bound 8
  filter_upwards [Real.tendsto_log_atTop.eventually_ge_atTop 1] with X hX
  have hp : 0 ≤ Real.log X := by linarith
  rw [Real.norm_of_nonneg (by positivity : 0 ≤ (1 + Real.log X) ^ 3),
    Real.norm_of_nonneg (by positivity : 0 ≤ Real.log X ^ 3)]
  calc
    _ ≤ (2 * Real.log X) ^ 3 := by gcongr; linarith
    _ = _ := by ring

/-- No lower bound on the positive exponent is required. -/
theorem brown_count_subpower {s : ℝ} (hs : 0 < s) :
    brownCount =o[atTop] (fun X : ℝ => X ^ s) := by
  apply brown_count_log_cube.trans_isLittleO
  simpa only [Real.rpow_natCast] using isLittleO_log_rpow_rpow_atTop ((3 : ℕ) : ℝ) hs

theorem brown_half_exponent :
    (brownCount =O[atTop] (fun X : ℝ => X ^ ((1 : ℝ) / 2))) ∧
    (1 : ℝ) / 2 < 12 * Real.sqrt 2 - 16 := by
  refine ⟨(brown_count_subpower (by norm_num : (0 : ℝ) < 1 / 2)).isBigO, ?_⟩
  nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), Real.sqrt_nonneg 2]

end Brocard.Approximation
