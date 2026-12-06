import Mathlib

/-!
Claim J4.5: for primes p ≠ e and k > 0, if e^a divides k, e^(a+1) divides n! and n! + p =
m^k, then p^(e−1) ≡ 1 modulo e^(a+1).
-/

namespace Brocard.PrimeShift

/-- An exponent prime power forces a higher Fermat congruence on the shift. -/
theorem exponent_prime_power {n p m k e a : ℕ} (hp : p.Prime) (he : e.Prime)
    (hne : e ≠ p) (hk : 0 < k) (hexp : e^a ∣ k) (hfac : e^(a+1) ∣ n.factorial)
    (h : n.factorial+p=m^k) : p^(e-1) ≡ 1 [MOD e^(a+1)] := by
  have hm : m.Coprime e := by
    apply Nat.Coprime.symm
    apply he.coprime_iff_not_dvd.mpr
    intro hd
    have hd' := hd.trans (dvd_pow_self m (Nat.ne_of_gt hk))
    rw [← h] at hd'
    have hdF := (dvd_pow_self e (by omega : a+1 ≠ 0)).trans hfac
    exact hne (((Nat.dvd_prime hp).mp ((Nat.dvd_add_right hdF).mp hd')).resolve_left he.ne_one)
  have hm1 := Nat.ModEq.pow_totient (hm.pow_right (a+1))
  rw [Nat.totient_prime_pow_succ he] at hm1
  have hmod := (Nat.modEq_zero_iff_dvd.mpr hfac).add_right p
  rw [zero_add,h] at hmod
  obtain ⟨b,hb⟩ := hexp
  calc
    p^(e-1) ≡ (m^k)^(e-1) [MOD e^(a+1)] := hmod.symm.pow _
    _ = (m^(e^a*(e-1)))^b := by
      rw [← pow_mul, ← pow_mul, hb]
      ring
    _ ≡ 1 [MOD e^(a+1)] := by simpa using hm1.pow b

end Brocard.PrimeShift
