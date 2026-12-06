import Mathlib

/-!
Claim H1.16: the final counting inequalities of the sharp-gap proof are inconsistent.
-/

namespace Brocard.SharpBoundary

/-- The enlarged box has more reduced fractions than a quadratic character
kernel can hold once the elementary counting estimates are supplied. -/
theorem box_contradiction {h D count : ℕ} (hh : 2048≤h)
    (hcount : 8*h^2 ≤ 15*count+285*h)
    (hker : 2*count≤D) (hsize : D<(h+1)^2) : False := by
  have large := Nat.mul_le_mul_right h hh
  nlinarith only [hcount,hker,hsize,large,hh]

end Brocard.SharpBoundary
