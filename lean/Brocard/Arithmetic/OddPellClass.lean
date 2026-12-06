import Mathlib

/-!
Claim A6.22: for Pell solutions u, w, the product (x(u) + 1)(x(uw²) + 1) is a square and the
x-coordinates of u and uw² have the same parity.
-/

namespace Brocard.Descent

/-- Multiplying by a square Pell unit preserves the square class
of x+1 whenever this coordinate is nonzero. This identity has no divisions. -/
theorem trace_odd_class {D : ℤ} (u w : Pell.Solution₁ D) :
    (u.x + 1) * ((u * w^2).x + 1) =
      ((u.x + 1) * w.x + D * u.y * w.y)^2 := by
  rw [pow_two w]
  simp only [Pell.Solution₁.x_mul, Pell.Solution₁.y_mul]
  linear_combination (D * w.y^2) * u.prop - (u.x + 1) * w.prop

theorem trace_odd_power {D : ℤ} (u : Pell.Solution₁ D) (j : ℕ) :
    IsSquare ((u.x + 1) * ((u^(2*j+1)).x + 1)) := by
  have he : u^(2*j+1) = u * (u^j)^2 := by
    rw [← pow_mul, ← pow_succ', Nat.mul_comm j 2]
  rw [he, trace_odd_class]
  exact ⟨_, pow_two _⟩

/-- Rational coordinates have the same parity on an odd Pell coset. -/
theorem trace_odd_parity {D : ℤ} (u w : Pell.Solution₁ D) :
    (2 : ℤ) ∣ (u * w^2).x - u.x := by
  refine ⟨D * w.y * (u.x*w.y + u.y*w.x), ?_⟩
  rw [pow_two w]
  simp only [Pell.Solution₁.x_mul, Pell.Solution₁.y_mul]
  linear_combination u.x * w.prop

end Brocard.Descent
