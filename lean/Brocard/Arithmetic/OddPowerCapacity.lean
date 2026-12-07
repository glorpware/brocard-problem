import Mathlib
import Brocard.Arithmetic.BlockCapacity

/-!
Claim A8.29: a consecutive q-th power factor forces the power capacity
inequality, for any positive exponent q. Draft, not built.
-/

namespace Brocard.OddCapacity

theorem odd_power_capacity {N u v q : ℕ} (hq : 0 < q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q) :
    N ≤ 2 * (blockCapacity N (fun p => q ∣ N.factorization p)) ^ 2 := by
  let C := blockCapacity N (fun p => q ∣ N.factorization p)
  have hc := block_capacity_factorization N (fun p => q ∣ N.factorization p)
  have huq : u ^ q ≠ 0 := pow_ne_zero _ (by omega)
  have hN0 : N ≠ 0 := by rw [hN]; exact mul_ne_zero huq hv.ne'
  have hcop : (u ^ q).Coprime v := by
    rcases hadj with h | h
    · rw [h]; simp
    · rw [← h, Nat.coprime_comm]; simp
  have hdiv : u ^ q ∣ C := by
    apply (Nat.factorization_prime_le_iff_dvd huq hc.1).mpr
    intro p hp
    by_cases hqdiv : q ∣ N.factorization p
    · rw [hc.2, Finsupp.filter_apply_pos _ _ hqdiv]
      exact ((Nat.factorization_le_iff_dvd huq hN0).mpr ⟨v, hN⟩) p
    · have hpz : (u ^ q).factorization p = 0 := by
        by_contra hn
        have hpu := Nat.dvd_of_factorization_pos hn
        have hnv : ¬p ∣ v := fun hd =>
          (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpu, hd⟩) hcop
        apply hqdiv
        rw [hN, Nat.factorization_mul_apply_of_coprime hcop,
          Nat.factorization_eq_zero_of_not_dvd hnv, add_zero, Nat.factorization_pow]
        simpa [Finsupp.smul_apply, nsmul_eq_mul] using
          (dvd_mul_right q (u.factorization p))
      rw [hpz]
      exact Nat.zero_le _
  have hx : u ^ q ≤ C := Nat.le_of_dvd (Nat.pos_of_ne_zero hc.1) hdiv
  have hvb : v ≤ 2 * u ^ q := by
    rcases hadj with h | h <;> omega
  calc
    N = u ^ q * v := hN
    _ ≤ u ^ q * (2 * u ^ q) := Nat.mul_le_mul_left _ hvb
    _ = 2 * (u ^ q) ^ 2 := by ring
    _ ≤ 2 * C ^ 2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hx _)

end Brocard.OddCapacity
