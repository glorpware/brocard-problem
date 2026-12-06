import Mathlib

/-!
Claim B1.1: for a modulus M > 0 and any n ≥ M, n! + 1 leaves the same remainder as 1
modulo M. No fixed modulus can rule out all large n.
-/

namespace Brocard

theorem eventual_local_square (M n : ℕ) (hM : 0 < M) (hn : M ≤ n) :
    (n.factorial + 1) % M = 1 % M := by
  obtain ⟨q, hq⟩ := Nat.dvd_factorial hM hn
  rw [hq, Nat.add_comm, Nat.add_mul_mod_self_left]

end Brocard
