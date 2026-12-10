import Mathlib

/-! Claim N4.41.
# Two-way CRT small-side bound (N4.41)

This is the elementary size implication used before CRT reconstruction.
It does not formalize the modular equations, asymptotic dominance, or
factorial character systems. Unbuilt and unaudited draft.
-/

namespace Brocard.CharacterCoreCRT

theorem small_side (u v m : ℕ) (h : u * v < m * m) :
    u < m ∨ v < m := by
  by_contra! hn
  exact (not_le_of_gt h) (Nat.mul_le_mul hn.1 hn.2)

end Brocard.CharacterCoreCRT
