import Mathlib

/-! Claim N4.57.
# A large opposite factor forces a small factor

Auxiliary draft for N4.53. The full-modulus CRT and density law are not
formalized. No pinned Lean build or axiom audit was performed.
-/

namespace Brocard.FreeMass

theorem small_factor_of_large_other {x y m V : ℕ}
    (hm : 0 < m) (hprod : x * y = m * V) (hy : m ≤ y) : x ≤ V := by
  by_contra! hV
  have h₁ : m * V < m * x := Nat.mul_lt_mul_of_pos_left hV hm
  have h₂ : m * x ≤ x * y := calc
    m * x = x * m := Nat.mul_comm _ _
    _ ≤ x * y := Nat.mul_le_mul_left x hy
  exact (not_lt_of_ge (h₂.trans_eq hprod)) h₁

end Brocard.FreeMass
