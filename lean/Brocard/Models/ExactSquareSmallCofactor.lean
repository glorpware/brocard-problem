import Mathlib
import Brocard.Models.CofactorGap
import Brocard.Problem.Statement

/-!
Claim R2.3: with Q coprime to n!, Q ≤ n forces a solution and Q > 1 forces a large square.
-/

namespace Brocard.ExactMultiplier

/-- Equivalent input using natural subtraction; positivity excludes truncation. -/
theorem exact_square_sub {n m Q : ℕ} (hQ : 0 < Q) (hc : Q.Coprime n.factorial)
    (he : m^2-1 = n.factorial*Q) :
    (Q ≤ n → Brocard.IsSolution n m) ∧
    (1 < Q → 1+(n+1)*n.factorial ≤ m^2) := by
  have hp := Nat.mul_pos (Nat.factorial_pos n) hQ
  have h : m^2=n.factorial*Q+1 := by omega
  constructor
  · intro hqn
    rcases gap hQ hc with e|e
    · subst Q
      simpa [Brocard.IsSolution] using h.symm
    · have := (next_prime_spec n).1
      omega
  · intro hq
    rcases gap hQ hc with e|e
    · omega
    · have hn : n+1 ≤ Q := (next_prime_spec n).1.trans_le e
      have hh := Nat.mul_le_mul_right n.factorial hn
      rw [h,Nat.mul_comm n.factorial]
      omega

end Brocard.ExactMultiplier
