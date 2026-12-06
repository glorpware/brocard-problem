import Mathlib
import Brocard.Side.ConicNorm

/-!
Claim N3.4: x² + y² = 2F is solvable over ℚ iff F is a sum of two rational squares.
-/

namespace Brocard.NormRay

/-- The symmetric bracket is the unweighted sum-of-two-squares norm over ℚ. -/
theorem rational_midpoint_iff {F : ℚ} :
    (∃ x y : ℚ, x^2 + y^2 = 2*F) ↔ (∃ X Y : ℚ, X^2+Y^2=F) := by
  simpa [show (1:ℚ)+1=2 by norm_num] using (conic_iff_quadratic_norm (a:=1) (b:=1) (d:=1) (u:=1) (F:=F)
    (by norm_num) (by norm_num) (by norm_num))

end Brocard.NormRay
