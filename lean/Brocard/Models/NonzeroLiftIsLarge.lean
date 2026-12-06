import Mathlib

/-!
Claim R3.9: a nonzero digit makes the product exceed M·a for a ≤ M.
-/

namespace Brocard.RootTransport

/-- A nonzero lift lies beyond every potential descendant with multiplication factor ≤ M. -/
theorem nonzero_lift_delay {x t M a : ℕ} (hM : 0 < M) (ht : 0 < t) (ha : a ≤ M) :
    M*a < (x+t*M)*(x+t*M+1) := by
  have hm : M ≤ x+t*M := by
    have h := Nat.mul_le_mul_right M (show 1 ≤ t by omega)
    omega
  calc
    M*a ≤ M*M := Nat.mul_le_mul_left _ ha
    _ ≤ (x+t*M)*(x+t*M) := Nat.mul_le_mul hm hm
    _ < (x+t*M)*(x+t*M+1) := Nat.mul_lt_mul_of_pos_left (Nat.lt_succ_self _) (by omega)

end Brocard.RootTransport
