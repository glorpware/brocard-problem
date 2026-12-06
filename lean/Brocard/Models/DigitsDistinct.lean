import Mathlib

/-!
Claim R3.14: the two digits differ for primes p ≥ 5.
-/

namespace Brocard.RootTransport

/-- The two Wilson digits differ in odd prime characteristic. -/
theorem distinct_prime_digits {p : ℕ} [hp : Fact p.Prime] (h : 5 ≤ p) (x : ZMod p) :
    4*x ≠ 4*(x+1) := by
  have hp4 : (4 : ZMod p) ≠ 0 := by
    change ((4 : ℕ) : ZMod p) ≠ 0
    rw [Ne, ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega)
  intro e
  exact hp4 (by linear_combination -e)

end Brocard.RootTransport
