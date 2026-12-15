-- --- Imports --- --

import drafts.ConditionalHeight.Height

/-!
Claim E8.6. For n at least 100000, the weighted cost of the primes of n!/4 is
bounded by five factorial differences, a subtraction at n/2 and a remainder.

See §3. All divisions in the arguments to F and Q are natural divisions.
Legendre's formula is applied on a common finite index set, including zero terms.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open Finset

-- --- Factorial quantities --- --

----------------------------------------------------------------
/-- Logarithm of the natural factorial. -/
def F (n : ℕ) : ℝ := Real.log (n.factorial : ℝ)

----------------------------------------------------------------
/-- A combination whose principal terms in n log n cancel. -/
def Q (n : ℕ) : ℝ := F n - F (n / 2) - F (n / 3) - F (n / 5) + F (n / 30)

----------------------------------------------------------------
/-- The full right side of inequality (4). -/
def majorant (n : ℕ) : ℝ :=
  11 * (Q n + Q (n / 6) + Q (n / 36) + Q (n / 216) + Q (n / 1296)) -
    4 * Q (n / 2) + 11 / 7776 * F n

-- --- Residues and weights --- --

----------------------------------------------------------------
/-- The integer coefficient in Q at a single prime power. -/
private def residue (u : ℕ) : ℤ :=
  (u : ℤ) - ↑(u / 2) - ↑(u / 3) - ↑(u / 5) + ↑(u / 30)

----------------------------------------------------------------
/-- Use the integer coefficient in a real weighted sum. -/
private def f (u : ℕ) : ℝ := residue u

----------------------------------------------------------------
/-- Prove periodicity and check one period. -/
private theorem f_range (u : ℕ) : 0 ≤ f u ∧ f u ≤ 1 := by
  have hperiod (v : ℕ) : residue (v + 30) = residue v := by
    unfold residue
    omega
  have h : 0 ≤ residue u ∧ residue u ≤ 1 := by
    refine Nat.strong_induction_on u ?_
    intro v ih
    by_cases hv : v < 30
    · interval_cases v <;> norm_num [residue]
    · have e := hperiod (v - 30)
      rw [Nat.sub_add_cancel (by omega : 30 ≤ v)] at e
      rw [e]
      exact ih (v - 30) (by omega)
  unfold f
  exact_mod_cast h

----------------------------------------------------------------
/-- The integers from one through five all have coefficient one. -/
private theorem f_first {u : ℕ} (hu : 1 ≤ u) (hu' : u < 6) : f u = 1 := by
  interval_cases u <;> norm_num [f, residue]

----------------------------------------------------------------
/-- Contribution of one prime power before multiplication by log p. -/
private def powerWeight (u : ℕ) : ℝ :=
  11 * (f u + f (u / 6) + f (u / 36) + f (u / 216) + f (u / 1296)) -
    4 * f (u / 2) + 11 / 7776 * u

----------------------------------------------------------------
/-- Use the leading base-six digit below 6^5 and the remainder for larger inputs. -/
private theorem powerWeight_lower {u : ℕ} (hu : 1 ≤ u) : 7 ≤ powerWeight u := by
  have h₀ := (f_range u).1
  have h₁ := (f_range (u / 6)).1
  have h₂ := (f_range (u / 36)).1
  have h₃ := (f_range (u / 216)).1
  have h₄ := (f_range (u / 1296)).1
  have h₅ := (f_range (u / 2)).2
  have hnonneg : 0 ≤ (u : ℝ) := Nat.cast_nonneg _
  unfold powerWeight
  by_cases h : u < 6
  · linarith [f_first hu h]
  by_cases h' : u < 36
  · linarith [f_first (u := u / 6) (by omega) (by omega)]
  by_cases h'' : u < 216
  · linarith [f_first (u := u / 36) (by omega) (by omega)]
  by_cases h''' : u < 1296
  · linarith [f_first (u := u / 216) (by omega) (by omega)]
  by_cases h₆ : u < 7776
  · linarith [f_first (u := u / 1296) (by omega) (by omega)]
  have htail : 7776 ≤ (u : ℝ) := by exact_mod_cast le_of_not_gt h₆
  linarith

----------------------------------------------------------------
/-- Unused powers cannot decrease the upper bound. -/
private theorem powerWeight_nonneg (u : ℕ) : 0 ≤ powerWeight u := by
  by_cases hu : u = 0
  · norm_num [hu, powerWeight, f, residue]
  exact le_trans (by norm_num) (powerWeight_lower (u := u) (by omega))

-- --- The support of the quarter factorial --- --

----------------------------------------------------------------
/-- Keep the first term of Legendre's formula. -/
private theorem first_multiple {n p : ℕ} (hp : p.Prime) :
    n / p ≤ n.factorial.factorization p := by
  rw [Nat.factorization_factorial hp (show Nat.log p n < Nat.log p n + 2 by omega)]
  simpa only [pow_one] using Finset.single_le_sum (f := fun j : ℕ => n / p ^ j)
    (fun _ _ => Nat.zero_le _) (show 1 ∈ Ico 1 (Nat.log p n + 2) by rw [mem_Ico]; omega)

----------------------------------------------------------------
/-- Division by four removes two copies of the prime two. -/
private theorem four_two : (4 : ℕ).factorization 2 = 2 := by
  rw [show (4 : ℕ) = 2 * 2 by decide, Nat.factorization_mul (by decide) (by decide),
    Finsupp.add_apply, Nat.prime_two.factorization_self]

----------------------------------------------------------------
/-- Division by four leaves every odd prime exponent unchanged. -/
private theorem four_other {p : ℕ} (hp : p.Prime) (h : p ≠ 2) :
    (4 : ℕ).factorization p = 0 := by
  apply Nat.factorization_eq_zero_of_not_dvd
  rw [show (4 : ℕ) = 2 ^ 2 by decide]
  intro hd
  exact h ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow hd))

----------------------------------------------------------------
/-- Verify both valuation gates for the quarter factorial from the first multiples. -/
theorem large_exponents {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    0 < N ∧ 72 ≤ N.factorization 2 ∧ 5 ≤ N.factorization 3 := by
  have hN : 0 < N := by have h := Nat.factorial_pos n; omega
  have h₂ := first_multiple (n := n) Nat.prime_two
  have h₃ := first_multiple (n := n) Nat.prime_three
  rw [hF, Nat.factorization_mul (by decide) hN.ne', Finsupp.add_apply, four_two] at h₂
  rw [hF, Nat.factorization_mul (by decide) hN.ne', Finsupp.add_apply,
    four_other Nat.prime_three (by decide)] at h₃
  omega

----------------------------------------------------------------
/-- The quarter factorial retains all prime divisors of each earlier factorial. -/
private theorem support_inclusion {n N m : ℕ} (hn : 100000 ≤ n)
    (hF : n.factorial = 4 * N) (hm : m ≤ n) :
    m.factorial.primeFactors ⊆ N.primeFactors := by
  obtain ⟨hN, h₂, _⟩ := large_exponents hn hF
  intro p hp
  obtain ⟨hpr, hd, _⟩ := Nat.mem_primeFactors.mp hp
  refine Nat.mem_primeFactors.mpr ⟨hpr, ?_, hN.ne'⟩
  by_cases h : p = 2
  · subst p
    exact Nat.dvd_of_factorization_pos (by omega)
  have hpos := hpr.factorization_pos_of_dvd (Nat.factorial_ne_zero n)
    (hd.trans (Nat.factorial_dvd_factorial hm))
  rw [hF, Nat.factorization_mul (by decide) hN.ne', Finsupp.add_apply,
    four_other hpr h, zero_add] at hpos
  exact Nat.dvd_of_factorization_pos hpos.ne'

----------------------------------------------------------------
/-- A simple prime is odd and has exactly one multiple up to n. -/
private theorem first_weight {n N p : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N)
    (hp : p ∈ N.primeFactors) : weight (N.factorization p) ≤ powerWeight (n / p) := by
  obtain ⟨hpr, hd, hN⟩ := Nat.mem_primeFactors.mp hp
  have hpn : p ≤ n := hpr.dvd_factorial.mp (by rw [hF]; exact dvd_mul_of_dvd_right hd 4)
  have hu : 1 ≤ n / p := (Nat.le_div_iff_mul_le hpr.pos).mpr (by simpa using hpn)
  unfold weight
  split
  next h =>
    have hne : p ≠ 2 := by
      intro e
      subst p
      have h₂ := (large_exponents hn hF).2.1
      omega
    have htop := first_multiple (n := n) hpr
    rw [hF, Nat.factorization_mul (by decide) hN, Finsupp.add_apply,
      four_other hpr hne, h] at htop
    have he : n / p = 1 := by omega
    norm_num [he, powerWeight, f, residue]
  next => exact powerWeight_lower hu

-- --- Prime power expansions --- --

----------------------------------------------------------------
/-- First extend the prime support by zeros, then extend the sum over powers by zeros. -/
private theorem expand_F {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N)
    (m : ℕ) (hm : m ≤ n) :
    F m = ∑ p ∈ N.primeFactors, ∑ j ∈ Ico 1 (n + 1),
      ((m / p ^ j : ℕ) : ℝ) * Real.log p := by
  rw [F, Real.log_nat_eq_sum_factorization, Finsupp.sum, Nat.support_factorization]
  calc
    _ = ∑ p ∈ N.primeFactors, (m.factorial.factorization p : ℝ) * Real.log p := by
      apply sum_subset (support_inclusion hn hF hm)
      intro p _ hp
      have he : m.factorial.factorization p = 0 := by
        by_contra h
        exact hp (Finsupp.mem_support_iff.mpr h)
      rw [he, Nat.cast_zero, zero_mul]
    _ = _ := by
      apply sum_congr rfl
      intro p hp
      have hl : Nat.log p m < n + 1 := Nat.lt_succ_of_le ((Nat.log_le_self _ _).trans hm)
      rw [Nat.factorization_factorial (Nat.prime_of_mem_primeFactors hp) hl,
        Nat.cast_sum, Finset.sum_mul]

----------------------------------------------------------------
/-- Counting multiples commutes with the change of scale. -/
private theorem exchange (m d t : ℕ) : m / d / t = m / t / d := by
  rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm d t]

----------------------------------------------------------------
/-- Express each difference as a weighted sum over the same prime powers. -/
private theorem expand_Q {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N)
    (m : ℕ) (hm : m ≤ n) :
    Q m = ∑ p ∈ N.primeFactors, ∑ j ∈ Ico 1 (n + 1), f (m / p ^ j) * Real.log p := by
  have hm' (d : ℕ) := (Nat.div_le_self m d).trans hm
  rw [Q, expand_F hn hF m hm, expand_F hn hF _ (hm' 2), expand_F hn hF _ (hm' 3),
    expand_F hn hF _ (hm' 5), expand_F hn hF _ (hm' 30)]
  simp only [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro p _
  apply sum_congr rfl
  intro j _
  rw [exchange m 2, exchange m 3, exchange m 5, exchange m 30]
  unfold f residue
  -- Fix: push_cast also rewrote the natural divisions inside f.
  simp only [Int.cast_add, Int.cast_sub, Int.cast_natCast]
  ring

----------------------------------------------------------------
/-- Collect all six scales and the factorial remainder at each prime power. -/
private theorem expand_majorant {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    majorant n = ∑ p ∈ N.primeFactors, ∑ j ∈ Ico 1 (n + 1),
      powerWeight (n / p ^ j) * Real.log p := by
  rw [majorant, expand_Q hn hF n le_rfl, expand_Q hn hF _ (Nat.div_le_self n 6),
    expand_Q hn hF _ (Nat.div_le_self n 36), expand_Q hn hF _ (Nat.div_le_self n 216),
    expand_Q hn hF _ (Nat.div_le_self n 1296), expand_Q hn hF _ (Nat.div_le_self n 2),
    expand_F hn hF n le_rfl]
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro p _
  apply sum_congr rfl
  intro j _
  rw [exchange n 6, exchange n 36, exchange n 216, exchange n 1296, exchange n 2]
  unfold powerWeight
  ring

----------------------------------------------------------------
/-- Keep the first power of each prime and use nonnegativity for the rest. -/
theorem cost_le_majorant {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    cost N ≤ majorant n := by
  rw [cost, expand_majorant hn hF]
  apply Finset.sum_le_sum
  intro p hp
  have hl : 0 ≤ Real.log p :=
    Real.log_nonneg (by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).one_le)
  have hj : 1 ∈ Ico 1 (n + 1) := by rw [mem_Ico]; omega
  have ht := Finset.single_le_sum
    (f := fun j : ℕ => powerWeight (n / p ^ j) * Real.log p)
    (fun i _ => mul_nonneg (powerWeight_nonneg _) hl) hj
  rw [pow_one] at ht
  exact (mul_le_mul_of_nonneg_right (first_weight hn hF hp) hl).trans ht

end Brocard.Draft.ConditionalHeight
