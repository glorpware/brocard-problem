import Mathlib

/-! Claim T6.15 (draft auxiliary arithmetic only).
No build or axiom audit was performed. -/

namespace Brocard

theorem movingPrimeOrder543_no_prime (ell : ℕ)
    (hprime : Nat.Prime ell) (hdiv : 543 ∣ ell - 1)
    (hle : ell ≤ 723) : False := by
  obtain ⟨k, hk⟩ := hdiv
  have h2 := hprime.two_le
  have hell : ell = 544 := by omega
  subst ell
  exact (by decide : ¬ Nat.Prime 544) hprime

end Brocard
