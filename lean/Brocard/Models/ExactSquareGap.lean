import Mathlib
import Brocard.Models.CofactorGap
import Brocard.Problem.Statement

/-!
Claim R2.2: a square n!·Q + 1 with Q coprime to n! is Brown or at least p₊·n! + 1.
-/

namespace Brocard.ExactMultiplier

/-- At the least-prime threshold an exact-match square must be Brown or be
    displaced by at least an entire next-prime multiple of the factorial. -/
theorem exact_square_gap {n m Q : ℕ} (hQ : 0 < Q) (hc : Q.Coprime n.factorial)
    (he : m^2 = n.factorial*Q+1) :
    Brocard.IsSolution n m ∨ nextPrime n * n.factorial+1 ≤ m^2 := by
  rcases gap hQ hc with h|h
  · subst Q
    exact Or.inl (by simpa [Brocard.IsSolution] using he.symm)
  · right
    rw [he, Nat.mul_comm (nextPrime n)]
    exact Nat.add_le_add_right (Nat.mul_le_mul_left _ h) _

end Brocard.ExactMultiplier
