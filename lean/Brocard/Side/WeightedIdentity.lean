import Mathlib

/-!
Claim N3.1: a bracket with weights a, b lies on the conic b·x² + a·y² = (a+b)F.
-/

namespace Brocard.NormRay

/-- Eliminating the common shift from a rational bracket with weights a and b. -/
theorem weighted_identity {a b F t x y : ℚ}
    (hx : x ^ 2 = F - a*t) (hy : y ^ 2 = F + b*t) :
    b*x^2 + a*y^2 = (a+b)*F := by
  rw [hx, hy]
  ring

end Brocard.NormRay
