import Mathlib

/-!
Claim N1.1: for even k and an integer z ≥ 0, no k-th power is closer to F than the nearer
of z^k and (z+1)^k.
-/

namespace Brocard.QuarticMinimum

/-- Consecutive nonnegative even powers bracket every signed integer base in
    the distance problem. -/
theorem even_bracket {F z : ℤ} {k : ℕ} (hz : 0 ≤ z) (hk : Even k) (m : ℤ) :
    min (F-z^k) ((z+1)^k-F) ≤ |F-m^k| := by
  by_cases h : |m| ≤ z
  · have hu := pow_le_pow_left₀ (abs_nonneg m) h k
    rw [hk.pow_abs] at hu
    exact (min_le_left _ _).trans ((sub_le_sub_left hu F).trans (le_abs_self _))
  · have hu := pow_le_pow_left₀ (show 0 ≤ z+1 by omega) (show z+1 ≤ |m| by omega) k
    rw [hk.pow_abs] at hu
    exact (min_le_right _ _).trans (by linarith [neg_le_abs (F-m^k)])

end Brocard.QuarticMinimum
