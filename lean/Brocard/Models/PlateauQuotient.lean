import Mathlib
import Brocard.Models.PlateauCriterion

/-!
Claim R3.8: on a plateau the quotient is divided by a.
-/

namespace Brocard.RootTransport

/-- On a plateau the height is divided by the exact growth factor. -/
theorem plateau_height {M a : ℕ} (hM : 0 < M) (ha : 0 < a) (h : a ∣ height M hM) :
    a * height (M*a) (Nat.mul_pos hM ha) = height M hM := by
  have e := (plateau_iff hM ha).mpr h
  have z := height_eq (Nat.mul_pos hM ha)
  rw [e, ←height_eq hM, Nat.mul_assoc] at z
  exact Nat.eq_of_mul_eq_mul_left hM z

end Brocard.RootTransport
