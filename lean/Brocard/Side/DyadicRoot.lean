import Mathlib

/-!
Claim N4.66. If the product of two natural numbers is strictly below M², at least one factor is below M. N4.59 uses this step in its dyadic reconstruction.
-/

namespace Brocard.DyadicRoot

theorem small_root_of_product {x y W M : ℕ}
    (hprod : x * y = W) (hsize : W < M * M) :
    x < M ∨ y < M := by
  by_cases hx : x < M
  · exact Or.inl hx
  · right
    by_contra hy
    have hm : M * M ≤ x * y := Nat.mul_le_mul (Nat.le_of_not_gt hx) (Nat.le_of_not_gt hy)
    rw [hprod] at hm
    omega

end Brocard.DyadicRoot
