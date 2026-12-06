import Mathlib

/-!
Claim A6.11: if E = r + r²·O with r < O, then r is the remainder and r² the quotient of E
divided by O.
-/

namespace Brocard

/-- Euclidean division isolates both digits of the index-two residual equation. -/
theorem residual_digits {E O r : ℕ} (hr : r < O)
    (h : E = r + r^2 * O) :
    E % O = r ∧ E / O = r^2 := by
  have hp : 0 < O := by omega
  rw [h, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hr,
    Nat.add_mul_div_right _ _ hp, Nat.div_eq_of_lt hr, zero_add]
  exact ⟨rfl, rfl⟩

/-- Reconstruct the candidate identity from the quotient and remainder. -/
theorem residual_reconstruct {E O : ℕ} (h : E / O = (E % O)^2) :
    E = E % O + (E % O)^2 * O := by
  have he := Nat.mod_add_div E O
  rw [h, Nat.mul_comm O] at he
  exact he.symm

end Brocard
