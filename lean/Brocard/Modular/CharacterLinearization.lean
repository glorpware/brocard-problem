import Mathlib

/-!
Claim B5.2: if a variable x is either 0 with s = 0, or 1 with t − s = c, then
s = (t − c)·x. This is the algebra that turns the two cases of a character row into one
linear equation; it does not construct the matrix.
-/

namespace Brocard

theorem binary_character_linearization {R : Type*} [CommRing R] (s t c x : R)
    (h : (x = 0 ∧ s = 0) ∨ (x = 1 ∧ t - s = c)) : s = (t - c) * x := by
  rcases h with ⟨hx, hs⟩ | ⟨hx, hs⟩
  · simp [hx, hs]
  · rw [hx, mul_one]
    linear_combination -hs

end Brocard
