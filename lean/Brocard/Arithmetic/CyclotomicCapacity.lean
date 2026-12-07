import Mathlib
import Brocard.Arithmetic.BlockCapacity
import Brocard.Arithmetic.CyclotomicSupport

/-!
Claim A8.31: prime support of a cyclotomic factor gives a capacity
inequality for normalized odd-prime-power neighbors. Draft, not built.
-/

namespace Brocard.OddCapacity

theorem cyclotomic_capacity {N u v q : ℕ} (hq : q.Prime) (ho : Odd q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q) :
    N ^ (q - 1) ≤ 2 ^ (3 * q - 1) *
      (blockCapacity N (fun p => p = q ∨ q ∣ p - 1)) ^ (2 * q) := by
  letI : Fact q.Prime := ⟨hq⟩
  let B := blockCapacity N (fun p => p = q ∨ q ∣ p - 1)
  have hb := block_capacity_factorization N (fun p => p = q ∨ q ∣ p - 1)
  have hN0 : N ≠ 0 := by
    rw [hN]; exact mul_ne_zero (pow_ne_zero _ (by omega)) hv.ne'
  let F (t : ℤ) := (Polynomial.eval t (Polynomial.cyclotomic q ℤ)).natAbs
  have hFmul (t : ℤ) : F t * (t - 1).natAbs = (t ^ q - 1).natAbs := by
    have h := congrArg (Polynomial.eval t)
      (Polynomial.cyclotomic_prime_mul_X_sub_one ℤ q)
    have h' : Polynomial.eval t (Polynomial.cyclotomic q ℤ) * (t - 1) =
        t ^ q - 1 := by simpa using h
    simpa [F, Int.natAbs_mul] using congrArg Int.natAbs h'
  have hFdiv (t : ℤ) (d : ℕ) (hd : v = d * F t) : F t ∣ B := by
    have hf0 : F t ≠ 0 := by intro hf; simp [hf] at hd; omega
    have hfN : F t ∣ N := ⟨u ^ q * d, by rw [hN, hd]; ring⟩
    apply (Nat.factorization_prime_le_iff_dvd hf0 hb.1).mpr
    intro p hp
    by_cases hP : p = q ∨ q ∣ p - 1
    · rw [hb.2, Finsupp.filter_apply_pos _ _ hP]
      exact ((Nat.factorization_le_iff_dvd hf0 hN0).mpr hfN) p
    · have hn : ¬p ∣ F t := by
        intro hdvd
        haveI : Fact p.Prime := ⟨hp⟩
        have hdvd' : (p : ℤ) ∣ Polynomial.eval t (Polynomial.cyclotomic q ℤ) :=
          Int.natCast_dvd.mpr hdvd
        rcases Brocard.OddPowers.cyclotomic_prime_support hq.pos t hdvd' with h | h
        · exact hP (Or.inl ((Nat.prime_dvd_prime_iff_eq hp hq).mp h))
        · exact hP (Or.inr h)
      rw [Nat.factorization_eq_zero_of_not_dvd hn]
      exact Nat.zero_le _
  have hpow : u ^ q = u * u ^ (q - 1) := by
    conv_lhs => rw [show q = 1 + (q - 1) by omega, pow_add, pow_one]
  have hroot : u ^ (q - 1) ≤ 2 * B := by
    rcases hadj with hplus | hminus
    · have ht : (-(u : ℤ) - 1).natAbs = u + 1 := by
        rw [show -(u : ℤ) - 1 = -((u + 1 : ℕ) : ℤ) by push_cast; ring]
        simp
      have hvz : (-(u : ℤ)) ^ q - 1 = -(v : ℤ) := by
        rw [ho.neg_pow, show (v : ℤ) = (u : ℤ) ^ q + 1 by exact_mod_cast hplus]
        ring
      have hd : v = (u + 1) * F (-(u : ℤ)) := by
        simpa [ht, hvz, mul_comm] using (hFmul (-(u : ℤ))).symm
      have hf := Nat.le_of_dvd (Nat.pos_of_ne_zero hb.1) (hFdiv _ _ hd)
      have hm : u * u ^ (q - 1) ≤ u * (2 * B) := calc
        _ = u ^ q := hpow.symm
        _ ≤ v := by omega
        _ = (u + 1) * F (-(u : ℤ)) := hd
        _ ≤ (2 * u) * B := Nat.mul_le_mul (by omega) hf
        _ = u * (2 * B) := by ring
      exact Nat.le_of_mul_le_mul_left hm (by omega)
    · have ht : ((u : ℤ) - 1).natAbs = u - 1 := by
        rw [← Nat.cast_sub (by omega : 1 ≤ u)]
        simp
      have hvz : (u : ℤ) ^ q - 1 = (v : ℤ) := by
        have h : (v : ℤ) + 1 = (u : ℤ) ^ q := by exact_mod_cast hminus
        linarith
      have hd : v = (u - 1) * F (u : ℤ) := by
        simpa [ht, hvz, mul_comm] using (hFmul (u : ℤ)).symm
      have hf := Nat.le_of_dvd (Nat.pos_of_ne_zero hb.1) (hFdiv _ _ hd)
      have hp1 : 1 ≤ u ^ (q - 1) := Nat.one_le_iff_ne_zero.mpr
        (pow_ne_zero _ (by omega))
      have heq : u = (u - 1) + 1 := by omega
      have hm : (u - 1) * u ^ (q - 1) ≤ (u - 1) * B := calc
        _ ≤ v := by
          have h := hpow
          conv_rhs at h => rw [heq, add_mul, one_mul]
          omega
        _ = (u - 1) * F (u : ℤ) := hd
        _ ≤ (u - 1) * B := Nat.mul_le_mul_left _ hf
      have h := Nat.le_of_mul_le_mul_left hm (by omega : 0 < u - 1)
      omega
  have hvb : v ≤ 2 * u ^ q := by
    have hp : 0 < u ^ q := pow_pos (by omega) _
    rcases hadj with h | h <;> omega
  have hNb : N ≤ 2 * u ^ (2 * q) := calc
    N = u ^ q * v := hN
    _ ≤ u ^ q * (2 * u ^ q) := Nat.mul_le_mul_left _ hvb
    _ = 2 * u ^ (2 * q) := by rw [show 2 * q = q + q by omega, pow_add]; ring
  calc
    N ^ (q - 1) ≤ (2 * u ^ (2 * q)) ^ (q - 1) :=
      Nat.pow_le_pow_left hNb _
    _ = 2 ^ (q - 1) * (u ^ (q - 1)) ^ (2 * q) := by
      rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm (2 * q) (q - 1)]
    _ ≤ 2 ^ (q - 1) * (2 * B) ^ (2 * q) :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hroot _)
    _ = 2 ^ (3 * q - 1) * B ^ (2 * q) := by
      rw [mul_pow, ← mul_assoc, ← pow_add, show q - 1 + 2 * q = 3 * q - 1 by omega]

end Brocard.OddCapacity
