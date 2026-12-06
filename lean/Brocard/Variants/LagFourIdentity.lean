import Mathlib
import Brocard.Problem.Statement
import Brocard.Variants.ProductsOfFour

/-!
Claim H4.1: an identity relating solutions at n and n + 4.
-/

namespace Brocard.Windows

/-- A four-term Brown window still carries the original starting factorial. -/
theorem lag_four {n m M : ℕ} (h : Brocard.IsSolution n m)
    (h' : Brocard.IsSolution (n+4) M) :
    (M:ℤ)^2 + ((m:ℤ)-((n:ℤ)^2+5*n+5))^2 =
      ((m:ℤ)*((n:ℤ)^2+5*n+5)-1)^2 + 1 := by
  change n.factorial + 1=m^2 at h
  change (n+4).factorial+1=M^2 at h'
  rw [←Nat.factorial_mul_ascFactorial] at h'
  have hw := four_identity (n+1)
  zify at h h' hw
  linear_combination -h' + (↑n ^ 2 + 5 * ↑n + 5)^2 * h - h + ↑n.factorial * hw

end Brocard.Windows
