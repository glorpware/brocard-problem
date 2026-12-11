import Mathlib

/-! Unbuilt auxiliary scalar implication; not the analytic theorem. -/
namespace Brocard.HigherPowerMultiplier

theorem forced_block_gap (d t : ℤ) (hd : 0 < d) (ht : d ≤ t) :
    d^2 < t*(t+2) := by
  have htpos : 0 < t := lt_of_lt_of_le hd ht
  have hm : 0 ≤ (t-d)*(t+d) :=
    mul_nonneg (sub_nonneg.mpr ht) (by linarith)
  nlinarith

end Brocard.HigherPowerMultiplier
#print axioms Brocard.HigherPowerMultiplier.forced_block_gap
