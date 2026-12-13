import Mathlib

/-!
Claim N4.41. If the product of two natural numbers is less than m²,
at least one of the numbers is less than m.
-/

namespace Brocard.CharacterCoreCRT

theorem small_side (u v m : ℕ) (h : u * v < m * m) :
    u < m ∨ v < m := by
  by_contra! hn
  exact (not_le_of_gt h) (Nat.mul_le_mul hn.1 hn.2)

end Brocard.CharacterCoreCRT
