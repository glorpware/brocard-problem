import Mathlib

/-! Standalone auxiliary draft: scalar transfer of the sign-centroid bound.
    This does not formalize the factorial, sieve, or analytic applications. -/
namespace Brocard.LowHeightPacking

theorem aligned_group_bound
    (t w W d : ℝ) (ht : 0 < t) (hwd : d < w)
    (hsum : t ^ 2 * w ≤ t * W + t * (t - 1) * d) :
    t ≤ (W - d) / (w - d) := by
  have hpos : 0 < w - d := sub_pos.mpr hwd
  apply (le_div_iff₀ hpos).2
  by_contra h
  have hgt : W - d < t * (w - d) := lt_of_not_ge h
  have hprod := mul_lt_mul_of_pos_left hgt ht
  nlinarith

end Brocard.LowHeightPacking
#print axioms Brocard.LowHeightPacking.aligned_group_bound
