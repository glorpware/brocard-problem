import Mathlib

/-!
Claim A9.2: coordinates of the cube of a Pell solution, and gcd(A, 4A + 3) = gcd(A, 3).
-/

namespace Brocard.Stability

/-- Coordinates of a tripled positive Pell point. -/
theorem triple_coordinates {D : ℤ} (z : Pell.Solution₁ D) :
    (z^3).x = 4*z.x^3-3*z.x ∧ (z^3).y = z.y*(4*z.x^2-1) := by
  constructor <;> simp only [pow_succ, pow_zero, one_mul,
    Pell.Solution₁.x_mul, Pell.Solution₁.y_mul]
  · linear_combination -3*z.x*z.prop
  · linear_combination -z.y*z.prop

/-- When the radicand and the tripling factor meet, their gcd is exactly controlled by 3. -/
theorem triple_gcd (A : ℕ) : A.gcd (4*A+3) = A.gcd 3 := by
  rw [Nat.add_comm, Nat.gcd_add_mul_right_right]

end Brocard.Stability
