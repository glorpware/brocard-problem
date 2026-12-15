-- --- Imports --- --

import drafts.ConditionalHeight.TraceBounds

/-!
Claim E8.16. A failure of H forces a small product of the two neighbors
after retaining at most two copies of each prime on each side.

The necessary inequality (16) in docs/research/height-range.md.
The replay of finite bands is a separate computation.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

open Finset Real

variable {k N n p : ℕ}

-- --- Retaining two copies of each prime --- --

----------------------------------------------------------------
/-- The integer F(n) of the range calculation. -/
def capped (n : ℕ) : ℕ :=
  ∏ p ∈ n.primeFactors, p ^ min 2 (n.factorization p)

----------------------------------------------------------------
/-- The product of the charges on both sides of the trace. -/
def charge (k : ℕ) : ℕ := capped (k - 2) * capped (k + 2)

----------------------------------------------------------------
/-- Each factor in the product is positive. -/
theorem capped_pos (n : ℕ) : 0 < capped n :=
  Finset.prod_pos fun _ hp => pow_pos (Nat.prime_of_mem_primeFactors hp).pos _

----------------------------------------------------------------
/-- The argument to the logarithm is positive, even with empty products. -/
theorem charge_pos (k : ℕ) : 0 < charge k := Nat.mul_pos (capped_pos _) (capped_pos _)

----------------------------------------------------------------
/-- The part of a prime exponent above two, in logarithmic units. -/
private def excess (n p : ℕ) : ℝ := ((n.factorization p - 2 : ℕ) : ℝ) * log p

----------------------------------------------------------------
/-- Only the copies beyond the second contribute to the excess. -/
private theorem sum_excess (hk : 2 < k) (hd : n ∣ disc k) :
    (∑ p ∈ (disc k).primeFactors, excess n p) = log n - log (capped n) := by
  have he : (∑ p ∈ n.primeFactors, excess n p) =
      ∑ p ∈ (disc k).primeFactors, excess n p := by
    refine sum_subset (Nat.primeFactors_mono hd (disc_pos hk).ne') ?_
    intro p _ hp
    have h₀ : n.factorization p = 0 := by
      by_contra h
      exact hp (Finsupp.mem_support_iff.mpr h)
    simp [excess, h₀]
  rw [← he, Real.log_nat_eq_sum_factorization n, Finsupp.sum, Nat.support_factorization,
    capped, Nat.cast_prod]
  have hn (q : ℕ) (hq : q ∈ n.primeFactors) :
      ((q ^ min 2 (n.factorization q) : ℕ) : ℝ) ≠ 0 := by
    exact_mod_cast (pow_pos (Nat.prime_of_mem_primeFactors hq).pos
      (min 2 (n.factorization q))).ne'
  rw [log_prod hn, ← sum_sub_distrib]
  apply sum_congr rfl
  intro q _
  have hadd : (n.factorization q - 2 : ℕ) + min 2 (n.factorization q) = n.factorization q :=
    by omega
  have hr := congrArg (fun a : ℕ => (a : ℝ)) hadd
  -- Fix: 4.36 already reduces the lambda in congrArg.
  rw [Nat.cast_add] at hr
  rw [excess, Nat.cast_pow, log_pow]
  linear_combination log q * hr

----------------------------------------------------------------
/-- Both excesses are nonnegative on prime arguments. -/
private theorem excess_nonneg (n : ℕ) (hp : p.Prime) : 0 ≤ excess n p :=
  mul_nonneg (Nat.cast_nonneg _) (log_nonneg (by exact_mod_cast hp.one_le))

-- --- From local tests to a global necessary condition --- --

----------------------------------------------------------------
/-- Discard any negative credit and keep the excess of the selected neighbor. -/
private theorem weight_bound (hk : 2 < k) (ht : Tests k N) (hp : p.Prime) :
    (7 * (N.factorization p : ℝ) - 2 * weight (N.factorization p)) * log p ≤
      7 * (excess (k - 2) p + excess (k + 2) p) := by
  have h : N.factorization p ≤ 2 +
      (((k - 2).factorization p - 2) + ((k + 2).factorization p - 2)) := by
    have := side hk ht p
    omega
  have h' : (N.factorization p : ℝ) ≤ 2 +
      ((((k - 2).factorization p - 2 : ℕ) : ℝ) + (((k + 2).factorization p - 2 : ℕ) : ℝ)) :=
    by exact_mod_cast h
  have hw : 7 ≤ weight (N.factorization p) := by unfold weight; split <;> norm_num
  rw [excess, excess, ← add_mul, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (by linarith) (log_nonneg (by exact_mod_cast hp.one_le))

----------------------------------------------------------------
/-- The total score before the correction at 3 is bounded by the two excesses. -/
private theorem charged_cost (hk : 2 < k) (hn : 0 < N) (ht : Tests k N) :
    7 * log N - 2 * cost N ≤ 7 * (log (disc k) - log (charge k)) := by
  have hd := Nat.primeFactors_mono (divides hk hn ht) (disc_pos hk).ne'
  have hu : 7 * log N - 2 * cost N ≤
      ∑ p ∈ (disc k).primeFactors, 7 * (excess (k - 2) p + excess (k + 2) p) := by
    rw [Real.log_nat_eq_sum_factorization N, Finsupp.sum, Nat.support_factorization,
      cost, mul_sum, mul_sum, ← sum_sub_distrib]
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg hd ?_)
    · apply sum_le_sum
      intro p hp
      convert weight_bound hk ht (Nat.prime_of_mem_primeFactors hp) using 1
      ring
    · intro p hp _
      have hprime := Nat.prime_of_mem_primeFactors hp
      exact mul_nonneg (by norm_num) (add_nonneg (excess_nonneg _ hprime)
        (excess_nonneg _ hprime))
  rw [← mul_sum, sum_add_distrib, sum_excess hk (show k - 2 ∣ disc k from dvd_mul_right _ _),
    sum_excess hk (show k + 2 ∣ disc k from dvd_mul_left _ _)] at hu
  have ha := capped_pos (k - 2)
  have hb := capped_pos (k + 2)
  have hl : 0 < k - 2 := by omega
  rw [disc, charge, Nat.cast_mul, Nat.cast_mul, log_mul (by positivity) (by positivity),
    log_mul (by positivity) (by positivity)]
  linarith

----------------------------------------------------------------
set_option maxRecDepth 4096 in
/-- The necessary integer comparison used by the search, without a cutoff above k. -/
theorem failure_charge (hk : 2 < k) (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (ht : Tests k N) (hf : ¬Bound k N) :
    2 ^ 129 * 3 ^ 21 * charge k ^ 7 < k ^ 4 := by
  have hk₀ : 0 < k := by omega
  have hc := charge_pos k
  have hd := disc_pos hk
  have hdk : disc k < k ^ 2 := by
    unfold disc
    set a := k - 2
    have ha : k = a + 2 := by omega
    rw [ha]
    nlinarith
  have hd' : (disc k : ℝ) < (k : ℝ) ^ 2 := by exact_mod_cast hdk
  have hl := log_lt_log (by positivity) hd'
  rw [log_pow, Nat.cast_ofNat] at hl
  rw [Bound, sum_gain hn h₃, not_le] at hf
  -- Fix: keep the large powers symbolic through the cast and positivity checks.
  apply (Nat.cast_lt (α := ℝ)).mp
  simp only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
  rw [← Real.log_lt_log_iff (by positivity) (by positivity),
    log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
    log_pow, log_pow, log_pow, log_pow]
  push_cast
  linarith only [hf, hl, charged_cost hk hn ht, log_two_bounds.2]

----------------------------------------------------------------
/-- An integer certificate for a particular trace suffices for every assignment there. -/
theorem bound_of_charge (hk : 2 < k) (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (ht : Tests k N) (hc : k ^ 4 ≤ 2 ^ 129 * 3 ^ 21 * charge k ^ 7) : Bound k N :=
  Classical.byContradiction fun hf => (not_lt_of_ge hc) (failure_charge hk hn h₃ ht hf)

end Brocard.Draft.ConditionalHeight.Traces
