import Mathlib.Algebra.GroupWithZero.Nat
import Mathlib.Tactic.Common

/-!
Claim M4.1: F + p = b^i and F·R + p = b^(i+d) give F·(R−1) = b^i·(b^d − 1).
-/

namespace Brocard.CommonBase

/-- Factoring the difference of two powers that received the same shift. -/
theorem difference_identity {b i d F R p : ℕ}
    (h₁ : F + p = b^i) (h₂ : F*R+p = b^(i+d)) :
    F*(R-1) = b^i*(b^d-1) := by
  rw [Nat.mul_sub,Nat.mul_sub,mul_one,mul_one,← pow_add,← h₂,← h₁]
  omega

end Brocard.CommonBase
