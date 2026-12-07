import Mathlib

/-!
Claim A8.53: rational scalar margin for the explicit cubic cutoff.
The logarithmic mass lower bound is a hypothesis, not a result of Lean.

Draft, not built or audited.
-/

namespace Brocard.OddCapacity

theorem explicit_cubic_mass_margin {n t F W : ℝ} (hn : 0 ≤ n)
    (ht : 2 ^ 29 ≤ t) (hF : F ≤ n * t)
    (hW : n * ((37191 : ℝ) / 204800 * t - 44) ≤ W) :
    17 * F ≤ 96 * W := by
  have hm : (17 : ℝ) / 96 * t ≤ 37191 / 204800 * t - 44 := by
    norm_num at ht ⊢
    linarith
  have hmul := mul_le_mul_of_nonneg_left hm hn
  nlinarith only [hF, hW, hmul]

end Brocard.OddCapacity
