import Mathlib

/-!
Claim A6.7: for a Pell solution with x, y > 0, the y-coordinate of its (k+1)-th power is
at least x^k.
-/

namespace Brocard

/-- Powers of a positive Pell element have at least this growth in their second coordinate. -/
theorem pell_y_growth {D : ℤ} (u : Pell.Solution₁ D) (hx : 0 < u.x)
    (hy : 0 < u.y) (k : ℕ) : u.x^k ≤ (u^(k+1)).y := by
  induction k with
  | zero =>
    simp only [zero_add, pow_one, pow_zero]
    omega
  | succ k ih =>
    have hxk := Pell.Solution₁.x_pow_pos hx (k+1)
    have hstep := mul_le_mul_of_nonneg_right ih hx.le
    rw [pow_succ u (k+1), Pell.Solution₁.y_mul, pow_succ u.x]
    linarith [mul_nonneg hxk.le hy.le]

end Brocard
