import Mathlib
import Brocard.Arithmetic.SharedDivisor

/-!
Claim A6.8: the square of a Pell solution has x-coordinate x₂ with x₂ + 1 = 2x², so the
upper factor (x₂ + 1)/2 is a square. The solution at n = 7 is such a double.
-/

namespace Brocard

/-- The upper factor is a square for a doubled Pell point. -/
theorem pell_double_upper {D : ℤ} (u : Pell.Solution₁ D) :
    (u^2).x + 1 = 2 * u.x^2 := by
  rw [pow_two, Pell.Solution₁.x_mul]
  linear_combination -u.prop

theorem seven_is_double :
    (((pellBase 6)^2).x = 71) ∧ (7 : ℕ).factorial = 4 * 6^2 * (6^2 - 1) := by
  constructor
  · have h := pell_double_upper (pellBase 6)
    norm_num [pellBase] at h ⊢
    omega
  · decide

end Brocard
