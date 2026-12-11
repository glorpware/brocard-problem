-- --- Imports --- --

import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim V5.6. If n ≥ 9 and n! + 1 = m², then either m is neither 1 nor −1
modulo 12, or there is a prime 5 ≤ p ≤ ⌈n/2⌉ for which m is neither 1 nor −1
modulo 3p. In particular p ≤ n − 3 whenever the second alternative holds.
-/

namespace Brocard.Alternating

-- --- The two sides of the factorial --- --

----------------------------------------------------------------
/-- The square grows by a factor less than four at every step. -/
private theorem factorial_gt_square {n : ℕ} (hn : 9 ≤ n) :
    (2 ^ n + 1) ^ 2 < n.factorial := by
  induction n, hn using Nat.le_induction with
  | base => norm_num [Nat.factorial]
  | succ n hn ih =>
    rw [Nat.factorial_succ, pow_succ 2 n]
    have hstep : 4 * n.factorial ≤ (n + 1) * n.factorial :=
      Nat.mul_le_mul_right _ (by omega)
    nlinarith only [ih, hstep, Nat.zero_le (2 ^ n)]

----------------------------------------------------------------
/-- A side avoiding all small primes would divide the middle binomial coefficient. -/
private theorem side_has_prime {n x y : ℕ} (hn : 9 ≤ n)
    (hf : n.factorial = 4 * (x * y)) (hy : y ≤ x + 1) :
    ∃ p : ℕ, p.Prime ∧ p ≤ (n + 1) / 2 ∧ p ∣ x := by
  let k := (n + 1) / 2
  have hk : k ≤ n := by dsimp [k]; omega
  have hx : x ∣ n.factorial := by
    rw [hf]
    exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
  have hcommon : ¬ x.Coprime k.factorial := by
    intro hcop
    have hother : x.Coprime (n - k).factorial :=
      Nat.Coprime.coprime_dvd_right (Nat.factorial_dvd_factorial (by dsimp [k]; omega)) hcop
    rw [← Nat.choose_mul_factorial_mul_factorial hk] at hx
    have hd : x ∣ n.choose k :=
      hcop.dvd_of_dvd_mul_right (hother.dvd_of_dvd_mul_right hx)
    have hsize : 2 * x ≤ 2 ^ n := calc
      2 * x ≤ 2 * n.choose k := Nat.mul_le_mul_left _ (Nat.le_of_dvd (Nat.choose_pos hk) hd)
      _ ≤ 2 ^ n := by
        obtain ⟨j, rfl⟩ : ∃ j, n = j + 1 := ⟨n - 1, by omega⟩
        rw [pow_succ']
        exact Nat.mul_le_mul_left _ (Nat.choose_succ_le_two_pow j k)
    apply (factorial_gt_square hn).not_ge
    calc
      n.factorial = 4 * (x * y) := hf
      _ ≤ 4 * (x * (x + 1)) := by gcongr
      _ ≤ (2 * x + 1) ^ 2 := by nlinarith
      _ ≤ (2 ^ n + 1) ^ 2 := by gcongr
  obtain ⟨p, hp, hpx, hpk⟩ := Nat.Prime.not_coprime_iff_dvd.mp hcommon
  exact ⟨p, hp, hp.dvd_factorial.mp hpk, hpx⟩

-- --- Conflicting residues --- --

----------------------------------------------------------------
/-- A prime on the side opposite 6 rules out both signs at three times that prime. -/
private theorem mixed_order_of_six {x y k : ℕ} (hcop : x.Coprime y) (hy : 6 ∣ y)
    (hsmall : ∃ p : ℕ, p.Prime ∧ p ≤ k ∧ p ∣ x) :
    ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ k ∧ ¬ (3 * p ∣ 2 * y ∨ 3 * p ∣ 2 * x) := by
  obtain ⟨p, hp, hpk, hpx⟩ := hsmall
  have hpy : ¬ p ∣ y := fun h =>
    Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpx, h⟩ hcop
  have hp6 : ¬ p ∣ 6 := fun h => hpy (h.trans hy)
  have hp5 : 5 ≤ p := by
    by_contra! h
    interval_cases p <;> norm_num at hp6 <;> norm_num at hp
  have h3x : ¬ 3 ∣ x := fun h =>
    Nat.Prime.not_coprime_iff_dvd.mpr
      ⟨3, by decide, h, (by decide : 3 ∣ 6).trans hy⟩ hcop
  refine ⟨p, hp, hp5, hpk, ?_⟩
  rintro (h | h)
  · have hd : p ∣ 2 * y := (dvd_mul_left _ _).trans h
    exact (hp.dvd_mul.mp hd).elim (fun h2 => hp6 (h2.trans (by decide))) hpy
  · have hd : 3 ∣ 2 * x := (dvd_mul_right _ _).trans h
    omega

----------------------------------------------------------------
/-- The tested orders already detect inconsistent signs at primes through the midpoint. -/
theorem exists_mixed_order_obstruction {n m : ℕ} (hn : 9 ≤ n) (hs : IsSolution n m) :
    ¬ (12 ∣ m - 1 ∨ 12 ∣ m + 1) ∨
      ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ (n + 1) / 2 ∧ ¬ (3 * p ∣ m - 1 ∨ 3 * p ∣ m + 1) := by
  obtain ⟨a, hf, hm⟩ := (solution_iff_consecutive (by omega)).mp hs
  rw [show m - 1 = 2 * a by omega, show m + 1 = 2 * (a + 1) by omega]
  by_cases h : 12 ∣ 2 * a ∨ 12 ∣ 2 * (a + 1)
  · right
    rcases h with h | h
    · have hsmall := side_has_prime (x := a + 1) (y := a) hn
        (by rw [hf, mul_comm a]) (by omega)
      exact mixed_order_of_six (consecutive_coprime a).symm (by omega) hsmall
    · have hsmall := side_has_prime hn hf le_rfl
      obtain ⟨p, hp, hp5, hpk, hmiss⟩ :=
        mixed_order_of_six (consecutive_coprime a) (by omega) hsmall
      exact ⟨p, hp, hp5, hpk, fun h => hmiss h.symm⟩
  · exact Or.inl h

end Brocard.Alternating
