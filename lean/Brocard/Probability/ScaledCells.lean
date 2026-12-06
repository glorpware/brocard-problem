import Mathlib

/-!
Claim I2.3: multiplying roots by q ≥ 2 moves a displacement of at least 1/2 beyond 3/2.
-/

namespace Brocard.Dilation

/-- Without phase wrap, dilating by a square scales the underlying displacement. -/
theorem scaled_displacement (s u q : ℝ) :
    (q*s + q*u)^2 - (q*s)^2 = q^2*((s+u)^2-s^2) := by ring

/-- The doubled-or-larger root multiplier separates two centered unit cells. -/
theorem scaled_cell_separation {d q : ℝ} (hd : 1/2 ≤ d) (hq : 2 ≤ q) :
    3/2 < q^2*d := by
  have h4 : (4 : ℝ) ≤ q^2 := by nlinarith
  have h := mul_le_mul h4 hd (by norm_num : (0:ℝ) ≤ 1/2) (sq_nonneg q)
  linarith

end Brocard.Dilation
