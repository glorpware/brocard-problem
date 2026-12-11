import Mathlib

/-! Claim E3.36. Scalar identities for odd-prime weights. This file is NOT a formalization
of Tate uniformization, torsion actions, fields, or minimal discriminants. -/
namespace Brocard.FactorialFrey

theorem odd_prime_weight_identity (p m : ℚ) :
    1 + (m - 1) + p * m = (p + 1) * m := by
  ring

theorem odd_prime_average (p : ℚ) (hp : p ≠ 0) :
    p + p * (1 / p) = p + 1 := by
  field_simp [hp] <;> ring

theorem square_tower_log_interpolation (u v z w : ℚ) :
    (3 / 2 - w / 2) * (8 * u) + w * (2 * v + z) =
      (12 - 4 * w) * u + 2 * w * v + w * z := by
  ring

theorem different_cost_scalar (e w : ℕ) (h : e ≤ w + 1) :
    e ≤ 1 + w := by omega

end Brocard.FactorialFrey
