import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! Claim A8.62. The real scalar implication for the narrow-band cubic mass estimate. -/

namespace Brocard.OddCapacity

theorem narrow_band_cubic_margin {n t F W : ℝ} (hn : 0 ≤ n)
    (ht : 13500 ≤ t) (hF : F ≤ n * t)
    (hW : n * (((2 / 3 - 1 / 128) * (497 / 1000) * (103 / 200)) * t - 6) ≤ W) :
    F + 6 * n ≤ 6 * W := by
  have hm : t / 6 + 1 ≤ ((2 / 3 - 1 / 128) * (497 / 1000) * (103 / 200)) * t - 6 := by
    norm_num
    linarith
  have hmul := mul_le_mul_of_nonneg_left hm hn
  nlinarith only [hF, hW, hmul]

end Brocard.OddCapacity
