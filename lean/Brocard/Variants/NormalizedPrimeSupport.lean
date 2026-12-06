import Mathlib

/-!
Claim H5.1: if n ≥ 4 and n! = 4ab, then ab and n! have the same prime divisors.
-/

namespace Brocard.KnownBounds

/-- Removing four from a factorial at index at least four preserves every prime
in its support. Applied to the consecutive factors a,b, this proves the radical
identity in the quality bound. -/
theorem normalized_prime_support {n a b : ℕ} (hn : 4 ≤ n)
    (h : n.factorial = 4 * (a*b)) :
    (a*b).primeFactors = n.factorial.primeFactors := by
  have hn0 := Nat.factorial_ne_zero n
  have hab0 : a*b ≠ 0 := by omega
  have he : 8 ∣ n.factorial := (by decide : 8 ∣ Nat.factorial 4).trans
    (Nat.factorial_dvd_factorial hn)
  rw [h] at he
  have ht : 2 ∣ a*b := by omega
  ext p
  rw [Nat.mem_primeFactors_of_ne_zero hab0, Nat.mem_primeFactors_of_ne_zero hn0]
  constructor
  · rintro ⟨hp,hd⟩
    exact ⟨hp, h ▸ dvd_mul_of_dvd_right hd 4⟩
  · rintro ⟨hp,hd⟩
    refine ⟨hp, ?_⟩
    rw [h] at hd
    rcases hp.dvd_mul.mp hd with h4 | hab
    · have htwo := hp.dvd_of_dvd_pow (show p ∣ 2^2 by simpa using h4)
      rwa [(Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp htwo]
    · exact hab

end Brocard.KnownBounds
