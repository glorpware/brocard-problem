import Mathlib

/-!
Claim R3.5: a root survives modulo M·a exactly when a divides its quotient.
-/

namespace Brocard.RootTransport

/-- Divisibility of the old quotient decides survival at a larger modulus. -/
theorem survival_iff {M x j a : ℕ} (hM : 0 < M) (h : x*(x+1)=M*j) :
    M*a ∣ x*(x+1) ↔ a ∣ j := by
  rw [h]
  exact Nat.mul_dvd_mul_iff_left hM

end Brocard.RootTransport
