import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
Claim A8.55: scalar contradiction margin for the third-derivative cubic cutoff.
Only the rational arithmetic is here, conditional on the mass estimates.

The hypotheses isolate the analytic estimates from the scalar implication.
-/

namespace Brocard.OddCapacity

theorem third_derivative_cubic_margin {n t F W : ℝ} (hn : 0 ≤ n)
    (ht : 2 ^ 17 ≤ t) (hF : F ≤ n * t)
    (hW : n * ((657041 : ℝ) / 3840000 * t - 44) ≤ W) :
    F + 6 * n ≤ 6 * W := by
  have hm : t / 6 + 1 ≤ 657041 / 3840000 * t - 44 := by
    norm_num at ht ⊢
    linarith
  have hmul := mul_le_mul_of_nonneg_left hm hn
  nlinarith only [hF, hW, hmul]

end Brocard.OddCapacity
