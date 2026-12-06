import Mathlib
import Brocard.Models.LeastRoot

/-!
Claim R3.2: solvable exactly when the least root's product is below 2M.
-/

namespace Brocard.RootTransport

/-- There is a literal gap to the next possible product above a miss. -/
theorem hit_iff_first_window {M : ℕ} (hM : 0 < M) :
    (∃ x : ℕ, x*(x+1) = M) ↔ firstRoot M hM * (firstRoot M hM+1) < 2*M := by
  rw [hit_iff_height_one hM, ←height_eq hM]
  have hp := height_pos hM
  constructor
  · intro e
    rw [e,mul_one]
    omega
  · intro h
    by_contra! he
    have := Nat.mul_le_mul_left M (show 2 ≤ height M hM by omega)
    omega

end Brocard.RootTransport
