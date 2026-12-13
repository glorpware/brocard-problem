import Brocard.Analytic.FourRootChoices
import Brocard.Analytic.AlignedPacking

/-!
Claim C6.1. In a closed Brown window starting at N ≥ 4, normalize to
the even signed root. Every full dyadic block then agrees. The logarithmic
pair correlation is at most H log(2N) + 4 log 2, and the independent
square divisibility holds for arbitrary orientations. The proof also gives
a two-sided estimate with log 3 in place of 4 log 2 for distinct indices.
-/

namespace Brocard.Analytic

open Finset

variable {N H i j T p : ℕ} {u v : ℤ}

def blockSign (T : ℕ) (u : ℤ) (p : ℕ) : ℝ :=
  if (fullBlock T p : ℤ) ∣ u then 1 else -1

noncomputable def blockWeight (T p : ℕ) : ℝ := Real.log (fullBlock T p)

noncomputable def blockCorrelation (T : ℕ) (u v : ℤ) : ℝ :=
  ∑ p ∈ T.primeFactors, blockWeight T p * (blockSign T u p * blockSign T v p)

theorem block_mass (T : ℕ) :
    ∑ p ∈ T.primeFactors, blockWeight T p = Real.log T := by
  rw [Real.log_nat_eq_sum_factorization T]
  simp only [blockWeight, fullBlock, Nat.cast_pow, Real.log_pow]
  rfl

theorem block_weight_nonneg (T p : ℕ) : 0 ≤ blockWeight T p :=
  Real.log_natCast_nonneg _

theorem two_mem_quarter (hN : 4 ≤ N) : 2 ∈ (N.factorial / 4).primeFactors := by
  have he := (by decide : 8 ∣ Nat.factorial 4).trans (Nat.factorial_dvd_factorial hN)
  exact Nat.mem_primeFactors.mpr ⟨Nat.prime_two, by omega, (quarter_factorial_pos hN).ne'⟩

theorem even_factor_root {m : ℕ} (hN : 4 ≤ N) (hi : N ≤ i) (h : IsSolution i m) :
    ∃ x : ℤ, FactorRoot i x ∧ 2 ∣ x ∧ (fullBlock (N.factorial / 4) 2 : ℤ) ∣ x := by
  obtain ⟨a, _, _, ha⟩ := factor_roots_of_solution (hN.trans hi) h
  have hx := (ha a).mpr (Or.inl rfl)
  have he := full_block_placement (two_mem_quarter hN) (hx.base_dvd hN hi)
  norm_num only [Nat.cast_ofNat] at he
  by_cases h2 : (2 : ℤ) ∣ a
  · exact ⟨a, hx, h2, he.1.mpr h2⟩
  · exact ⟨-((a : ℤ) + 1), hx.flip, by omega, dvd_neg.mpr (he.2.mpr h2)⟩

/-- This identity also holds for arbitrary integers. The factorial hypothesis
enters only in estimating the two products. -/
theorem correlation_as_log (T : ℕ) (u v : ℤ) :
    blockCorrelation T u v = 2 * Real.log (agreementProduct T u v) - Real.log T := by
  have hm : (∑ p ∈ T.primeFactors with agrees T u v p, blockWeight T p) =
      Real.log (agreementProduct T u v) := by
    unfold agreementProduct blockWeight
    rw [Nat.cast_prod, Real.log_prod]
    intro p hp
    have h := Nat.pos_of_mem_primeFactors (mem_filter.mp hp).1
    unfold fullBlock
    positivity
  rw [← hm, ← block_mass, sum_filter, mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro p _
  by_cases hu : (fullBlock T p : ℤ) ∣ u <;> by_cases hv : (fullBlock T p : ℤ) ∣ v <;>
    simp [blockSign, agrees, hu, hv] <;> ring

theorem correlation_flip (hy : (T : ℤ) ∣ v * (v + 1)) (u : ℤ) :
    blockCorrelation T u (-(v + 1)) = -blockCorrelation T u v := by
  unfold blockCorrelation
  rw [← sum_neg_distrib]
  apply sum_congr rfl
  intro p hp
  obtain ⟨ha, hb⟩ := full_block_placement hp hy
  simp only [blockSign, dvd_neg, ha, hb]
  split_ifs <;> first | contradiction | ring

/-- Two consecutive-factor products control both diagonals simultaneously. -/
theorem diagonal_squares (hu : FactorRoot i u) (hv : FactorRoot j v) :
    (u - v) ^ 2 + (u + v + 1) ^ 2 =
      2 * ((i.factorial / 4 : ℕ) : ℤ) + 2 * ((j.factorial / 4 : ℕ) : ℤ) + 1 := by
  unfold FactorRoot at hu hv
  rw [← hu, ← hv]
  ring

theorem quarter_window (hN : 4 ≤ N) (hH : H ≤ N) (hi : N ≤ i) (hi' : i ≤ N + H) :
    i.factorial / 4 ≤ N.factorial / 4 * (2 * N) ^ H := by
  have hf : i.factorial ≤ N.factorial * (2 * N) ^ H := calc
    _ ≤ (N + H).factorial := Nat.factorial_le hi'
    _ = _ := (Nat.factorial_mul_ascFactorial N H).symm
    _ ≤ _ := Nat.mul_le_mul_left _ ((Nat.ascFactorial_le_pow_add N H).trans
      (Nat.pow_le_pow_left (by omega) H))
  rw [← four_mul_quarter_factorial (hN.trans hi), ← four_mul_quarter_factorial hN,
    Nat.mul_assoc] at hf
  omega

/-- The gap between factorials absorbs the additive one from the two squares. -/
theorem quarter_gap (hi : 4 ≤ i) (hij : i < j) :
    2 * (i.factorial / 4) + 1 ≤ j.factorial / 4 := by
  have hf : 3 * i.factorial ≤ j.factorial := calc
    _ ≤ (i + 1) * i.factorial := Nat.mul_le_mul_right _ (by omega)
    _ = (i + 1).factorial := (Nat.factorial_succ _).symm
    _ ≤ _ := Nat.factorial_le hij
  have := quarter_factorial_pos hi
  omega

theorem window_diagonal_bound (hN : 4 ≤ N) (hH : H ≤ N)
    (hi : N ≤ i) (hi' : i ≤ N + H) (hj : N ≤ j) (hj' : j ≤ N + H)
    (hij : i ≠ j) (hu : FactorRoot i u) (hv : FactorRoot j v) :
    (u - v).natAbs ^ 2 ≤ 3 * (N.factorial / 4) * (2 * N) ^ H := by
  have hh : 2 * (i.factorial / 4) + 2 * (j.factorial / 4) + 1 ≤
      3 * (N.factorial / 4) * (2 * N) ^ H := by
    rw [Nat.mul_assoc]
    rcases lt_or_gt_of_ne hij with h | h
    · have := quarter_gap (hN.trans hi) h
      have := quarter_window hN hH hj hj'
      omega
    · have := quarter_gap (hN.trans hj) h
      have := quarter_window hN hH hi hi'
      omega
  apply le_trans _ hh
  have h : (u - v) ^ 2 ≤
      2 * ((i.factorial / 4 : ℕ) : ℤ) + 2 * ((j.factorial / 4 : ℕ) : ℤ) + 1 := by
    rw [← diagonal_squares hu hv]
    exact le_add_of_nonneg_right (sq_nonneg _)
  have hs : ((u - v).natAbs : ℤ) ^ 2 = (u - v) ^ 2 := by rw [Int.natCast_natAbs, sq_abs]
  rw [← hs] at h
  exact_mod_cast h

theorem window_correlation_le (hN : 4 ≤ N) (hH : H ≤ N)
    (hi : N ≤ i) (hi' : i ≤ N + H) (hj : N ≤ j) (hj' : j ≤ N + H)
    (hij : i ≠ j) (hu : FactorRoot i u) (hv : FactorRoot j v) :
    blockCorrelation (N.factorial / 4) u v ≤ (H : ℝ) * Real.log (2 * N) + Real.log 3 := by
  let T := N.factorial / 4
  let A := agreementProduct T u v
  have ht : 0 < T := quarter_factorial_pos hN
  have ha : 0 < A := Nat.pos_of_ne_zero (fun hz => ht.ne' (by
    rw [← block_partition ht.ne' u v]; exact mul_eq_zero_of_left hz _))
  obtain ⟨he, _, hd, _⟩ := signed_agreements hN hi hj hij hu hv
  have hdvd : A ∣ (u - v).natAbs := by
    change agreementProduct (N.factorial / 4) u v ∣ _
    rw [he]
    exact Nat.gcd_dvd_right _ _
  have hab := (Nat.pow_le_pow_left (Nat.le_of_dvd (Int.natAbs_pos.mpr hd) hdvd) 2).trans
    (window_diagonal_bound hN hH hi hi' hj hj' hij hu hv)
  have hh : (A : ℝ) ^ 2 ≤ 3 * (T : ℝ) * (2 * (N : ℝ)) ^ H := by exact_mod_cast hab
  have hl := Real.log_le_log (by positivity) hh
  have hn : 0 < N := by omega
  rw [Real.log_pow, Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_pow] at hl
  push_cast at hl
  rw [correlation_as_log]
  change 2 * Real.log A - Real.log T ≤ _
  linarith only [hl]

theorem window_correlation_abs (hN : 4 ≤ N) (hH : H ≤ N)
    (hi : N ≤ i) (hi' : i ≤ N + H) (hj : N ≤ j) (hj' : j ≤ N + H)
    (hij : i ≠ j) (hu : FactorRoot i u) (hv : FactorRoot j v) :
    |blockCorrelation (N.factorial / 4) u v| ≤ (H : ℝ) * Real.log (2 * N) + Real.log 3 := by
  have h := window_correlation_le hN hH hi hi' hj hj' hij hu hv.flip
  rw [correlation_flip (hv.base_dvd hN hj)] at h
  exact abs_le.mpr ⟨neg_le.mp h, window_correlation_le hN hH hi hi' hj hj' hij hu hv⟩

/-- The arithmetic and the packing data for an arbitrary finite set in a
closed window. The independent square assertion quantifies over both signs. -/
theorem signed_window (hN : 4 ≤ N) (hH : H ≤ N) (S : Finset ℕ)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, IsSolution i m) :
    let T := N.factorial / 4
    ∃ x : ℕ → ℤ, Set.InjOn x (↑S : Set ℕ) ∧
      (∀ i ∈ S, FactorRoot i (x i) ∧ 2 ∣ x i ∧ (fullBlock T 2 : ℤ) ∣ x i ∧
        ∀ p ∈ T.primeFactors, ((fullBlock T p : ℤ) ∣ x i + 1 ↔ ¬ (fullBlock T p : ℤ) ∣ x i)) ∧
      (∀ i ∈ S, ∀ j ∈ S, i ≠ j →
        agreementProduct T (x i) (x j) = T.gcd (x i - x j).natAbs ∧
        |blockCorrelation T (x i) (x j)| ≤ (H : ℝ) * Real.log (2 * N) + Real.log 3) ∧
      SignPacking S T.primeFactors {2} (fun i => blockSign T (x i)) (blockWeight T)
        ((H : ℝ) * Real.log (2 * N) + 4 * Real.log 2) ∧
      (∀ i ∈ S, ∀ j ∈ S, i < j → ∀ u v : ℤ, FactorRoot i u → FactorRoot j v →
        let R : ℤ := (j.factorial / i.factorial : ℕ)
        (Int.gcd u v : ℤ) ^ 2 ∣ R * u - v ∧ R * u - v ≠ 0) := by
  intro T
  have hw (i : ℕ) : ∃ z : ℤ, i ∈ S → FactorRoot i z ∧ 2 ∣ z ∧ (fullBlock T 2 : ℤ) ∣ z := by
    by_cases hi : i ∈ S
    · obtain ⟨hl, _, m, hm⟩ := hS i hi
      obtain ⟨z, hz⟩ := even_factor_root hN hl hm
      exact ⟨z, fun _ => hz⟩
    · exact ⟨0, fun h => (hi h).elim⟩
  choose x hx using hw
  have hp (i) (hi : i ∈ S) (j) (hj : j ∈ S) (hij : i ≠ j) :
      agreementProduct T (x i) (x j) = T.gcd (x i - x j).natAbs ∧
      |blockCorrelation T (x i) (x j)| ≤ (H : ℝ) * Real.log (2 * N) + Real.log 3 := by
    obtain ⟨hl, hu, _⟩ := hS i hi
    obtain ⟨hl', hu', _⟩ := hS j hj
    exact ⟨(signed_agreements hN hl hl' hij (hx i hi).1 (hx j hj).1).1,
      window_correlation_abs hN hH hl hu hl' hu' hij (hx i hi).1 (hx j hj).1⟩
  refine ⟨x, ?_, ?_, hp, ?_, ?_⟩
  · intro i hi j hj he
    have hj' : FactorRoot j (x i) := he.symm ▸ (hx j hj).1
    exact (hx i hi).1.index_eq hj' (hN.trans (hS i hi).1) (hN.trans (hS j hj).1)
  · intro i hi
    obtain ⟨hu, he, hd⟩ := hx i hi
    exact ⟨hu, he, hd, fun _ h => hu.placement hN (hS i hi).1 h⟩
  · refine ⟨singleton_subset_iff.mpr (two_mem_quarter hN), fun p _ => block_weight_nonneg T p,
      fun i _ p _ => by simp [blockSign], ?_, ?_⟩
    · intro i hi j hj p hh
      simp [mem_singleton.mp hh, blockSign, (hx i hi).2.2, (hx j hj).2.2]
    · intro i hi j hj hij
      apply (le_trans (le_abs_self _) (hp i hi j hj hij).2).trans
      apply add_le_add_left
      have hh := Real.log_le_log (by norm_num : (0 : ℝ) < 3) (by norm_num : (3 : ℝ) ≤ 2 ^ 4)
      simpa only [Real.log_pow, Nat.cast_ofNat] using hh
  · intro i hi j hj hij u v hu hv
    exact (signed_agreements hN (hS i hi).1 (hS j hj).1 hij.ne hu hv).2.2.2.2 hij

end Brocard.Analytic
