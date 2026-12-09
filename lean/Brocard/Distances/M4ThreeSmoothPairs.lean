import Mathlib.Tactic.IntervalCases
import Brocard.Distances.IndexSpan
import Brocard.Distances.PrimeInMultiplier
import Brocard.Distances.CoprimeDivisorBound
import Brocard.Distances.SmoothBaseCutoff
import Brocard.Distances.DifferenceIdentity

/-!
Claim M4.12: the complete classification of positive shared shifts for bases
whose prime divisors are at most three. No bound on the base, the shift, or
the exponents is imposed in the statement, and abc is not used.
-/

namespace Brocard.CommonBase

private theorem multiplier_power_lt {F R p b i d : ℕ} (_hF : 0 < F)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    b ^ d < R := by
  have hpow : 2 ≤ b ^ d := le_trans hb (Nat.le_pow (by omega))
  rw [pow_add, ← h₁] at h₂
  by_contra! hle
  have hmul := Nat.mul_le_mul_left F hle
  nlinarith

private theorem no_small_prime_two_step (n q : ℕ) (hq : q = 2 ∨ q = 3) :
    ¬ q ∣ (n + 1) * (n + 2) - 1 := by
  have hpos : 1 ≤ (n + 1) * (n + 2) := by nlinarith
  rcases hq with rfl | rfl
  · have hm : ((n + 1) * (n + 2)) % 2 = 0 := by
      have h := Nat.mod_lt n (by decide : 0 < 2)
      have hc : n % 2 = 0 ∨ n % 2 = 1 := by omega
      rcases hc with h | h <;> simp [Nat.mul_mod, Nat.add_mod, h]
    intro hdiv
    have hz := Nat.mod_eq_zero_of_dvd hdiv
    omega
  · have hm : ((n + 1) * (n + 2)) % 3 ≠ 1 := by
      have h := Nat.mod_lt n (by decide : 0 < 3)
      have hc : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2 := by omega
      rcases hc with h | h | h <;> simp [Nat.mul_mod, Nat.add_mod, h]
    intro hdiv
    have hz := Nat.mod_eq_zero_of_dvd hdiv
    omega

private theorem three_smooth_witnesses :
    (2 : ℕ).factorial + 2 = 2 ^ 2 ∧ (3 : ℕ).factorial + 2 = 2 ^ 3 ∧
    (3 : ℕ).factorial + 3 = 3 ^ 2 ∧ (4 : ℕ).factorial + 3 = 3 ^ 3 ∧
    (4 : ℕ).factorial + 8 = 2 ^ 5 ∧ (5 : ℕ).factorial + 8 = 2 ^ 7 := by
  norm_num [Nat.factorial]

set_option maxHeartbeats 2000000 in
/-- Exactly three pairs of distinct positive factorial indices can receive a
positive common shift to two powers of a base supported on `{2,3}`. The six
parameters, including both exponents, are determined. -/
theorem three_smooth_positive_pairs {n t p b i d : ℕ} (hn : 1 ≤ n) (ht : 1 ≤ t)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hs : ∀ q, q.Prime → q ∣ b → q ≤ 3)
    (h₁ : n.factorial + p = b ^ i) (h₂ : (n + t).factorial + p = b ^ (i + d)) :
    (n = 2 ∧ t = 1 ∧ p = 2 ∧ b = 2 ∧ i = 2 ∧ d = 1) ∨
    (n = 3 ∧ t = 1 ∧ p = 3 ∧ b = 3 ∧ i = 2 ∧ d = 1) ∨
    (n = 4 ∧ t = 1 ∧ p = 8 ∧ b = 2 ∧ i = 5 ∧ d = 2) := by
  have hn72 : n < 72 := by
    have h := smooth_base_pair_cutoff (by decide : 2 ≤ 3) (by decide : Nat.Prime 5)
      (by decide : 3 < 5) hs (by omega) (by omega) hp h₁ h₂
    norm_num at h
    omega
  obtain ⟨q, hq, hqb, hqt⟩ := factorial_pair_span hp h₁ h₂
  have hq3 := hs q hq hqb
  have ht2 : t ≤ 2 := by omega
  have ht1 : t = 1 := by
    by_contra ht1
    have ht_eq : t = 2 := by omega
    subst t
    have hfac : (n + 2).factorial = n.factorial * ((n + 1) * (n + 2)) := by
      rw [Nat.factorial_succ, Nat.factorial_succ]
      ring
    rw [hfac] at h₂
    obtain ⟨r, hr, hrb, hrdiv⟩ := prime_in_multiplier (Nat.factorial_pos n) hp h₁ h₂
    have hr3 := hs r hr hrb
    have hr2 := hr.two_le
    exact no_small_prime_two_step n r (by omega) hrdiv
  subst t
  rw [Nat.factorial_succ, mul_comm (n + 1)] at h₂
  have hc5 : (5 : ℕ).Coprime b := (Nat.Prime.coprime_iff_not_dvd (by decide)).mpr (by
    intro hdiv
    have := hs 5 (by decide) hdiv
    omega)
  have hc7 : (7 : ℕ).Coprime b := (Nat.Prime.coprime_iff_not_dvd (by decide)).mpr (by
    intro hdiv
    have := hs 7 (by decide) hdiv
    omega)
  have hn15 : n < 15 := by
    by_contra! h15
    have hdiv : 125 ∣ n.factorial :=
      (by norm_num [Nat.factorial] : 125 ∣ (15 : ℕ).factorial).trans
        (Nat.factorial_dvd_factorial h15)
    have hco : (125 : ℕ).Coprime b := by simpa using hc5.pow_left 3
    have hsmall := coprime_divisor_lt (by omega : 1 < n + 1) hp (Nat.factorial_pos n)
      hdiv hco h₁ h₂
    omega
  have hn7 : n < 7 := by
    by_contra! h7
    have hdiv : 35 ∣ n.factorial :=
      (by norm_num [Nat.factorial] : 35 ∣ (7 : ℕ).factorial).trans
        (Nat.factorial_dvd_factorial h7)
    have hco : (35 : ℕ).Coprime b := by simpa using hc5.mul_left hc7
    have hsmall := coprime_divisor_lt (by omega : 1 < n + 1) hp (Nat.factorial_pos n)
      hdiv hco h₁ h₂
    omega
  have hpowlt := multiplier_power_lt (Nat.factorial_pos n) hp hb hd h₁ h₂
  have hbpow : b ≤ b ^ d := Nat.le_pow (by omega)
  have hbn : b ≤ n := by omega
  have hd3 : d < 3 := by
    by_contra! h3
    have hlo := Nat.pow_le_pow_right (by decide : 0 < 2) h3
    have hhi := Nat.pow_le_pow_left hb d
    norm_num at hlo
    omega
  have hD : n.factorial * n = b ^ i * (b ^ d - 1) := by
    simpa using difference_identity h₁ h₂
  have hpow2 : 2 ≤ b ^ d := le_trans hb hbpow
  have hDsmall : n.factorial * n ≤ 4320 := by
    have hfac : n.factorial ≤ (6 : ℕ).factorial := Nat.factorial_le (by omega)
    norm_num at hfac
    exact (Nat.mul_le_mul hfac (by omega : n ≤ 6)).trans (by decide)
  have hfirst : b ^ i ≤ 4320 :=
    (Nat.le_of_dvd (Nat.mul_pos (Nat.factorial_pos n) (by omega))
      (show b ^ i ∣ n.factorial * n from ⟨b ^ d - 1, hD⟩)).trans hDsmall
  have hi13 : i < 13 := by
    by_contra! h13
    have hlo := Nat.pow_le_pow_right (by decide : 0 < 2) h13
    have hhi := Nat.pow_le_pow_left hb i
    norm_num at hlo
    omega
  interval_cases n <;> interval_cases b <;> interval_cases i <;> interval_cases d <;>
    norm_num [Nat.factorial] at h₁ h₂ ⊢ <;> omega

end Brocard.CommonBase
