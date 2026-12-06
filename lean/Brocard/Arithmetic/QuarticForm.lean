import Mathlib

/-!
Claim A6.9: n! = 4t²(t² − 1) holds exactly when n! + 1 = (2t² − 1)².
-/

namespace Brocard

/-- The corresponding factorial has a quartic expression. -/
theorem quartic_iff (n : ℕ) (t : ℤ) :
    (n.factorial : ℤ) = 4 * t^2 * (t^2 - 1) ↔
      (n.factorial : ℤ) + 1 = (2 * t^2 - 1)^2 := by
  constructor <;> intro h <;> linear_combination h

end Brocard
