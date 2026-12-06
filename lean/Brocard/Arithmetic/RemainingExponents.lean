import Mathlib

/-!
Claim A8.15: a nonzero h whose prime factors are 2 and 3, divisible by neither 8 nor 9,
divides 12.
-/

namespace Brocard.OddPowers

/-- The finite exponent list left after the analytic cyclotomic exclusions. -/
theorem remaining_exponents {h : ℕ} (hh : h ≠ 0)
    (hp : ∀ p, p.Prime → p ∣ h → p=2 ∨ p=3)
    (h8 : ¬8 ∣ h) (h9 : ¬9 ∣ h) : h ∣ 12 := by
  apply (Nat.factorization_le_iff_dvd hh (by decide : 12 ≠ 0)).mp
  intro p
  by_cases h2 : p=2
  · subst p
    have hb : ¬ 3 ≤ h.factorization 2 := by
      intro ha
      exact h8 ((Nat.prime_two.pow_dvd_iff_le_factorization hh).mpr ha)
    have hv : 2 ≤ (12:ℕ).factorization 2 :=
      (Nat.prime_two.pow_dvd_iff_le_factorization (by decide : 12 ≠ 0)).mp (by decide)
    omega
  by_cases h3 : p=3
  · subst p
    have hb : ¬ 2 ≤ h.factorization 3 := by
      intro ha
      exact h9 (((by decide : Nat.Prime 3).pow_dvd_iff_le_factorization hh).mpr ha)
    have hv : 1 ≤ (12:ℕ).factorization 3 :=
      ((by decide : Nat.Prime 3).pow_dvd_iff_le_factorization (by decide : 12 ≠ 0)).mp (by decide)
    omega
  by_cases hpr : p.Prime
  · have hnd : ¬p ∣ h := fun hd => (hp p hpr hd).elim h2 h3
    rw [Nat.factorization_eq_zero_of_not_dvd hnd]
    exact Nat.zero_le _
  · rw [Nat.factorization_eq_zero_of_non_prime h hpr]
    exact Nat.zero_le _

end Brocard.OddPowers
