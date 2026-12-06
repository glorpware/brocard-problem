import Mathlib
import Brocard.Models.LeastRoot
import Brocard.Problem.Statement
import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim R3.3: n! + 1 is a square exactly when the quotient at n!/4 is 1.
-/

namespace Brocard.RootTransport

/-- The normalized factorial recovers precisely the genuine Brown equation. -/
theorem brown_iff_height_one {n M : ℕ} (hn : 2 ≤ n) (hM : 0 < M)
    (hF : n.factorial = 4*M) :
    (∃ m, Brocard.IsSolution n m) ↔ height M hM = 1 := by
  rw [← hit_iff_height_one hM]
  constructor
  · rintro ⟨m,hm⟩
    obtain ⟨x,hx,-⟩ := (Brocard.solution_iff_consecutive hn).mp hm
    exact ⟨x,by omega⟩
  · rintro ⟨x,hx⟩
    exact ⟨2*x+1,(Brocard.solution_iff_consecutive hn).mpr ⟨x,by omega,rfl⟩⟩

end Brocard.RootTransport
