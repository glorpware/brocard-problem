import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Brocard.Generalized.ValuationLock

/-!
Claim J2.2: a prime of A with exponent not divisible by k bounds the factorial index.
-/

namespace Brocard.PowerShift

/-- A uniform elementary threshold for locking a prime valuation. -/
theorem prime_power_in_factorial {q t n : ℕ} (hq : q.Prime)
    (hn : q*t ≤ n) : q^t ∣ n.factorial := by
  letI : Fact q.Prime := ⟨hq⟩
  apply dvd_trans _ (Nat.factorial_dvd_factorial hn)
  apply (padicValNat_dvd_iff_le (p := q) (Nat.factorial_ne_zero _)).2
  rw [padicValNat_factorial_mul]
  omega

theorem factorial_index_cap {q k t n : ℕ} (hq : q.Prime) {A m : ℤ}
    (hA : (q:ℤ)^t ∣ A) (hex : ¬ (q:ℤ)^(t+1) ∣ A) (hk : ¬ k ∣ t)
    (h : m^k = n.factorial+A) : n < q*(t+1) := by
  by_contra! hn
  apply hk
  apply valuation_lock hq _ hA hex h
  exact_mod_cast prime_power_in_factorial hq hn

end Brocard.PowerShift
