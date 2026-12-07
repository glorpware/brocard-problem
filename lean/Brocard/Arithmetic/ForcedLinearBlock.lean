import Mathlib
import Brocard.Arithmetic.PowerRootCoprime

/-!
Claim A8.23: for an odd prime exponent q, a prime-power block in the
non-power neighbor whose exponent is not divisible by q must divide
the corresponding linear factor when q does not divide p or p-1.
Draft, not built or axiom-audited.
-/

namespace Brocard.LargeExponent

theorem forced_linear_block {p q N u v : ℕ} (hp : p.Prime) (hq : q.Prime)
    (ho : Odd q) (hqp : ¬ q ∣ p) (hqm : ¬ q ∣ p - 1)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q)
    (he : ¬ q ∣ N.factorization p) :
    (v = u ^ q + 1 ∧ p ^ N.factorization p ∣ u + 1) ∨
      (v + 1 = u ^ q ∧ p ^ N.factorization p ∣ u - 1) := by
  have hcop : (u ^ q).Coprime v := by
    rcases hadj with h | h
    · rw [h]
      simp
    · rw [← h, Nat.coprime_comm]
      simp
  have hfac : N.factorization p = q * u.factorization p + v.factorization p := by
    rw [hN, Nat.factorization_mul_apply_of_coprime hcop, Nat.factorization_pow]
    simp [Finsupp.smul_apply, nsmul_eq_mul]
  have hpu : ¬ p ∣ u := by
    intro hd
    have hpow : p ∣ u ^ q := dvd_pow hd hq.ne_zero
    have hnv : ¬ p ∣ v := fun hdv =>
      (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpow, hdv⟩) hcop
    apply he
    rw [hfac, Nat.factorization_eq_zero_of_not_dvd hnv, add_zero]
    exact dvd_mul_right q _
  have hpos : 0 < N.factorization p := by
    by_contra! hh
    apply he
    have hh' : N.factorization p = 0 := by omega
    simp [hh']
  let M := p ^ N.factorization p
  have hM : M ≠ 0 := pow_ne_zero _ hp.ne_zero
  have htot : q.Coprime M.totient := by
    dsimp [M]
    rw [Nat.totient_prime_pow hp hpos, Nat.coprime_mul_iff_right]
    exact ⟨hq.coprime_iff_not_dvd.mpr (fun h => hqp (hq.dvd_of_dvd_pow h)),
      hq.coprime_iff_not_dvd.mpr hqm⟩
  have hdv : M ∣ v := by
    dsimp [M]
    rw [hfac, Nat.factorization_eq_zero_of_not_dvd hpu, mul_zero, zero_add]
    exact Nat.ordProj_dvd v p
  have hzv := (ZMod.natCast_eq_zero_iff v M).mpr hdv
  rcases hadj with h | h
  · have hz : (u : ZMod M) ^ q + 1 = 0 := by
      simpa [h] using hzv
    have hr : (-(u : ZMod M)) ^ q = 1 := by
      rw [ho.neg_pow]
      linear_combination -hz
    have hr' := pow_eq_one_of_totient_coprime hM hq.ne_zero htot (-(u : ZMod M)) hr
    have hlin : (u : ZMod M) + 1 = 0 := by
      linear_combination -hr'
    exact Or.inl ⟨h, (ZMod.natCast_eq_zero_iff (u + 1) M).mp (by simpa using hlin)⟩
  · have hh := congrArg (fun z : ℕ => (z : ZMod M)) h
    push_cast at hh
    rw [hzv, zero_add] at hh
    have hr := pow_eq_one_of_totient_coprime hM hq.ne_zero htot (u : ZMod M) hh.symm
    have hz : ((u - 1 : ℕ) : ZMod M) = 0 := by
      rw [Nat.cast_sub (by omega : 1 ≤ u), hr, Nat.cast_one, sub_self]
    exact Or.inr ⟨h, (ZMod.natCast_eq_zero_iff (u - 1) M).mp hz⟩

end Brocard.LargeExponent
