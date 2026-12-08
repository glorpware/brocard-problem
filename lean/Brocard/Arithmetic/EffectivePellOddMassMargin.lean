import Mathlib

/-!
Claim A6.33: scalar margin for the explicit high-index Pell exclusion.
Only the rational arithmetic is here; the analytic and index estimates
are hypotheses. Draft, not built or audited.
-/

namespace Brocard.PellIndex

theorem effective_odd_mass_margin {n t F W L : ℝ} (hn : 0 < n)
    (ht : 95000 ≤ t) (hF : F ≤ n * t)
    (hW : n * ((854393751 : ℝ) / 2560000000 * t - 8) ≤ W)
    (hL : L ≤ n) : F / 3 < W - 2 * L := by
  have hm : t / 3 + 3 ≤ 854393751 / 2560000000 * t - 8 := by
    norm_num
    linarith
  have hmul := mul_le_mul_of_nonneg_left hm hn.le
  nlinarith only [hn, hF, hW, hL, hmul]

end Brocard.PellIndex
