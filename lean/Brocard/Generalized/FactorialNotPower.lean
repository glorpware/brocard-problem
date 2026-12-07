import Mathlib.NumberTheory.Bertrand
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim J1.2: for n ≥ 2 and k ≥ 2, n! is not a k-th power.
-/

namespace Brocard.GeneralPower

/-- The zero-shift slice has no nontrivial power once n reaches 2. -/
theorem factorial_ne_power {n m k : ℕ} (hn : 2 ≤ n) (hk : 2 ≤ k) :
    n.factorial ≠ m^k := by
  obtain ⟨p,hp,hlo,hhi⟩ := Nat.exists_prime_lt_and_le_two_mul (n/2) (by omega)
  have hv := Brocard.factorial_valuation_one_upper_half hp (by omega : p ≤ n) (by omega : n < 2*p)
  intro he
  rw [he, Nat.factorization_pow] at hv
  change k * m.factorization p = 1 at hv
  have hd : k ∣ 1 := ⟨m.factorization p,hv.symm⟩
  have h := Nat.dvd_one.mp hd
  omega

end Brocard.GeneralPower
