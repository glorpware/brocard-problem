-- --- Imports --- --

import drafts.ConditionalHeight.Trace

/-!
Claim E8.12. H holds through trace 2^53. It also holds at every trace
when the only prime in the support is three.

Uncompiled draft. Only the value part of the local tests enters the proof.
No global inequality or normalized jet is assumed.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

open Finset Real

-- --- Traces and local contacts --- --

----------------------------------------------------------------
/-- The discriminant written as a product of two positive neighbors for k > 2. -/
def disc (k : ℕ) : ℕ := (k - 2) * (k + 2)

----------------------------------------------------------------
/-- The hypothesis on every local root in H. -/
def Tests (k N : ℕ) : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], LocalTest p k (N.factorization p)

----------------------------------------------------------------
/-- The conclusion of H at a specific trace and choice of exponents. -/
def Bound (k N : ℕ) : Prop :=
  (∑ p ∈ N.primeFactors, gain p (N.factorization p) * log p) ≤ log k / 3 + 3

variable {k N p : ℕ}

----------------------------------------------------------------
/-- Positivity allows comparison of prime factorizations. -/
theorem disc_pos (hk : 2 < k) : 0 < disc k :=
  Nat.mul_pos (by omega : 0 < k - 2) (by omega : 0 < k + 2)

----------------------------------------------------------------
/-- The exponents of the discriminant add, including at two. -/
theorem disc_order (hk : 2 < k) (q : ℕ) :
    (disc k).factorization q = (k - 2).factorization q + (k + 2).factorization q := by
  rw [disc, Nat.factorization_mul (by omega) (by omega), Finsupp.add_apply]

----------------------------------------------------------------
/-- Existence is needed before specializing a test universal in the root. -/
theorem local_root (k p : ℕ) [Fact p.Prime] :
    ∃ z : PadicAlgCl p, z ^ 2 + 1 = (k : PadicAlgCl p) * z := by
  obtain ⟨x, hx⟩ := IsAlgClosed.exists_pow_nat_eq
    ((k : PadicAlgCl p) ^ 2 - 4) (show 0 < 2 by decide)
  refine ⟨((k : PadicAlgCl p) + x) / 2, ?_⟩
  linear_combination hx / 4

----------------------------------------------------------------
/-- The squared distance to a sign is a natural number times a unit. -/
theorem contact_sq [Fact p.Prime] {z ε : PadicAlgCl p} {c : ℕ}
    (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) (hε : ε = 1 ∨ ε = -1)
    (hc : (c : PadicAlgCl p) = k - 2 * ε) :
    (z - ε) * (z - ε) = (c : PadicAlgCl p) * z := by
  have hsq : ε ^ 2 = 1 := by rcases hε with rfl | rfl <;> norm_num
  rw [hc]
  linear_combination hz + hsq

----------------------------------------------------------------
/-- Recover the exact exponent from the norm, before making a jet estimate. -/
theorem contact [Fact p.Prime] {z ε : PadicAlgCl p} {c : ℕ}
    (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) (hε : ε = 1 ∨ ε = -1)
    (hc : (c : PadicAlgCl p) = k - 2 * ε) (hc₀ : c ≠ 0) :
    ‖z - ε‖ = scale p ((c.factorization p : ℝ) / 2) := by
  have h := congrArg norm (contact_sq hz hε hc)
  rw [norm_mul, norm_mul, root_unit hz, mul_one, norm_nat hc₀] at h
  have he : scale p ((c.factorization p : ℝ) / 2) *
      scale p ((c.factorization p : ℝ) / 2) = scale p (c.factorization p) := by
    rw [← scale_add, add_halves]
  nlinarith only [h, he, norm_nonneg (z - ε), scale_pos p ((c.factorization p : ℝ) / 2)]

----------------------------------------------------------------
/-- The two sign choices need no agreement from one prime to the next. -/
theorem side (hk : 2 < k) (ht : Tests k N) (q : ℕ) :
    N.factorization q ≤ (k - 2).factorization q ∨
    N.factorization q ≤ (k + 2).factorization q := by
  by_cases hp : q.Prime
  · letI : Fact q.Prime := ⟨hp⟩
    by_cases he : N.factorization q = 0
    · exact Or.inl (by omega)
    obtain ⟨z, hz⟩ := local_root k q
    have hj := ht q z hz
    rw [ite_eq_right he] at hj
    obtain ⟨ε, hε, _, hv, _⟩ := hj
    rcases hε with rfl | rfl
    · have hc : ((k - 2 : ℕ) : PadicAlgCl q) = k - 2 * (1 : PadicAlgCl q) := by
        rw [Nat.cast_sub hk.le, Nat.cast_ofNat, mul_one]
      rw [contact hz (Or.inl rfl) hc (by omega)] at hv
      exact Or.inl (by exact_mod_cast (div_le_div_iff_of_pos_right
        (by norm_num : (0 : ℝ) < 2)).mp ((scale_strict q).le_iff_ge.mp hv))
    · have hc : ((k + 2 : ℕ) : PadicAlgCl q) = k - 2 * (-1 : PadicAlgCl q) := by
        push_cast
        ring
      rw [contact hz (Or.inr rfl) hc (by omega)] at hv
      exact Or.inr (by exact_mod_cast (div_le_div_iff_of_pos_right
        (by norm_num : (0 : ℝ) < 2)).mp ((scale_strict q).le_iff_ge.mp hv))
  · rw [Nat.factorization_eq_zero_of_not_prime N hp]
    exact Or.inl (Nat.zero_le _)

----------------------------------------------------------------
/-- Every assignment passing H divides the discriminant. -/
theorem divides (hk : 2 < k) (hn : 0 < N) (ht : Tests k N) : N ∣ disc k := by
  apply (Nat.factorization_le_iff_dvd hn.ne' (disc_pos hk).ne').mp
  intro q
  rw [disc_order hk]
  have := side hk ht q
  omega

-- --- Bounds from primes on the support --- --

----------------------------------------------------------------
/-- The whole power of three divides a single neighbor. -/
private theorem small_of_single (hk : 2 < k) (hn : 0 < N) (ht : Tests k N)
    (hs : ∀ q ∈ N.primeFactors, q = 3) : N ≤ 2 * k := by
  have aux (c : ℕ) (hc : c ≠ 0) (hle : N.factorization 3 ≤ c.factorization 3) :
      N ≤ c := by
    apply Nat.le_of_dvd (Nat.pos_of_ne_zero hc)
    apply (Nat.factorization_le_iff_dvd hn.ne' hc).mp
    intro q
    by_cases hq : N.factorization q = 0
    · rw [hq]
      exact Nat.zero_le _
    have hmem : q ∈ N.primeFactors := Finsupp.mem_support_iff.mpr hq
    rwa [hs q hmem]
  rcases side hk ht 3 with h | h
  · exact (aux (k - 2) (by omega) h).trans (by omega)
  · exact (aux (k + 2) (by omega) h).trans (by omega)

----------------------------------------------------------------
/-- A second prime contributes its full weight in addition to the cost at 3. -/
private theorem pair_cost (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (hp : p ∈ N.primeFactors) (hne : p ≠ 3) :
    7 * log 3 + weight (N.factorization p) * log p ≤ cost N := by
  have hmem : 3 ∈ N.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_three, Nat.dvd_of_factorization_pos (by omega), hn.ne'⟩
  have hsub : ({3, p} : Finset ℕ) ⊆ N.primeFactors := by
    intro q hq
    simp only [mem_insert, mem_singleton] at hq
    rcases hq with rfl | rfl <;> assumption
  have h := Finset.sum_le_sum_of_subset_of_nonneg
    (f := fun q => weight (N.factorization q) * log q) hsub (by
      intro q hq _
      have hq' : (1 : ℝ) ≤ q := by exact_mod_cast (Nat.prime_of_mem_primeFactors hq).one_le
      exact mul_nonneg (by unfold weight; split <;> norm_num) (log_nonneg hq'))
  have hw : weight (N.factorization 3) = 7 := by
    rw [weight, ite_eq_right (by omega : N.factorization 3 ≠ 1)]
  rw [Finset.sum_pair hne.symm, hw, Nat.cast_ofNat] at h
  exact h

----------------------------------------------------------------
/-- Both neighbors are divisible by 2^b. The unchosen one supplies the spare factor. -/
private theorem spare (hk : 2 < k) (hn : 0 < N) (ht : Tests k N) (b : ℕ)
    (h₁ : 2 ^ b ∣ k - 2) (h₂ : 2 ^ b ∣ k + 2) : 2 ^ b * N ∣ disc k := by
  have ht' := (Nat.factorization_le_iff_dvd hn.ne' (disc_pos hk).ne').mpr (divides hk hn ht)
  apply (Nat.factorization_le_iff_dvd (by positivity) (disc_pos hk).ne').mp
  intro q
  rw [Nat.factorization_mul (by positivity) hn.ne', Finsupp.add_apply]
  by_cases he : q = 2
  · subst q
    rw [Nat.factorization_pow_self Nat.prime_two, disc_order hk]
    have hm := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : k - 2 ≠ 0)).mp h₁
    have hp := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : k + 2 ≠ 0)).mp h₂
    have := side hk ht 2
    omega
  · rw [Nat.prime_two.factorization_pow, Finsupp.single_eq_of_ne he, zero_add]
    exact ht' q

----------------------------------------------------------------
/-- A support consisting solely of three works at every eligible trace. -/
theorem single_prime (hk : 2 < k) (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (ht : Tests k N) (hs : ∀ q ∈ N.primeFactors, q = 3) : Bound k N := by
  have hk₀ : 0 < k := by omega
  have hnr : (N : ℝ) ≤ 2 * k := by exact_mod_cast small_of_single hk hn ht hs
  have hl := log_le_log (by positivity) hnr
  rw [log_mul (by norm_num) (by positivity)] at hl
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast (by omega : 1 ≤ k)
  have hc : 0 ≤ cost N := by
    unfold cost
    refine Finset.sum_nonneg fun q hq => ?_
    exact mul_nonneg (by unfold weight; split <;> norm_num)
      (log_nonneg (by exact_mod_cast (Nat.prime_of_mem_primeFactors hq).one_le))
  rw [Bound, sum_gain hn h₃]
  linarith only [hl, log_nonneg hk', hc, log_two_bounds.2, log_three_bounds.1]

-- --- Uniform estimate --- --

----------------------------------------------------------------
/-- Convert unused factors of two into the logarithmic saving in (15). -/
private theorem with_saving (hk : 2 < k) (hu : k ≤ 2 ^ 53)
    (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (b : ℕ) (hd : 2 ^ b * N ∣ disc k)
    (hs : 14 * log 3 + 28 * log 2 ≤ 7 * b * log 2 + 2 * cost N) :
    Bound k N := by
  have hk₀ : 0 < k := by omega
  have hdk : disc k < k ^ 2 := by
    unfold disc
    set u := k - 2
    have he : k = u + 2 := by omega
    rw [he]
    nlinarith
  have hc : (2 : ℝ) ^ b * N < (k : ℝ) ^ 2 := by
    exact_mod_cast (Nat.le_of_dvd (disc_pos hk) hd).trans_lt hdk
  have hlog := log_lt_log (by positivity) hc
  rw [log_mul (by positivity) (by positivity), log_pow, log_pow, Nat.cast_ofNat] at hlog
  have hk' : (k : ℝ) ≤ 2 ^ 53 := by exact_mod_cast hu
  have hmax := log_le_log (by positivity) hk'
  rw [log_pow, Nat.cast_ofNat] at hmax
  rw [Bound, sum_gain hn h₃]
  linarith only [hlog, hmax, hs, log_two_bounds.1, log_two_bounds.2, log_three_bounds.1]

----------------------------------------------------------------
/-- Pay the saving at 2 with the unused neighbor and the weight of the prime. -/
private theorem with_two (hk : 2 < k) (hu : k ≤ 2 ^ 53)
    (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3)
    (ht : Tests k N) (htwo : 2 ∈ N.primeFactors) : Bound k N := by
  have he := Nat.prime_two.factorization_pos_of_dvd hn.ne' (Nat.dvd_of_mem_primeFactors htwo)
  have hw := pair_cost hn h₃ htwo (by decide)
  rw [Nat.cast_ofNat] at hw
  have h := side hk ht 2
  by_cases hs : N.factorization 2 = 1
  · have hd : 2 ∣ k - 2 ∨ 2 ∣ k + 2 := by
      rw [Nat.prime_two.dvd_iff_one_le_factorization (by omega : k - 2 ≠ 0),
        Nat.prime_two.dvd_iff_one_le_factorization (by omega : k + 2 ≠ 0)]
      omega
    apply with_saving hk hu hn h₃ 1 (spare hk hn ht 1 (by norm_num; omega) (by norm_num; omega))
    rw [weight, ite_eq_left hs] at hw
    push_cast
    linarith only [hw, log_two_bounds.1]
  · have hd : 2 ^ 2 ∣ k - 2 ∨ 2 ^ 2 ∣ k + 2 := by
      rw [Nat.prime_two.pow_dvd_iff_le_factorization (by omega : k - 2 ≠ 0),
        Nat.prime_two.pow_dvd_iff_le_factorization (by omega : k + 2 ≠ 0)]
      omega
    norm_num at hd
    apply with_saving hk hu hn h₃ 2 (spare hk hn ht 2 (by norm_num; omega) (by norm_num; omega))
    rw [weight, ite_eq_right hs] at hw
    push_cast
    linarith only [hw]

----------------------------------------------------------------
/-- Verify H for all assignments through 2^53, retaining the original lower cutoff. -/
theorem height_through_53 (hk : 2 ^ 36 ≤ k) (hu : k ≤ 2 ^ 53)
    (hn : 0 < N) (h₃ : 5 ≤ N.factorization 3) (ht : Tests k N) : Bound k N := by
  have hk' : 2 < k := by omega
  by_cases hall : ∀ q ∈ N.primeFactors, q = 3
  · exact single_prime hk' hn h₃ ht hall
  push Not at hall
  obtain ⟨q, hq, hne⟩ := hall
  by_cases he : q = 2
  · subst q
    exact with_two hk' hu hn h₃ ht hq
  have hmin := (Nat.prime_of_mem_primeFactors hq).two_le
  have hq' : (2 : ℝ) ^ 2 ≤ q := by exact_mod_cast (show 2 ^ 2 ≤ q by omega)
  have hl := log_le_log (by norm_num) hq'
  rw [log_pow, Nat.cast_ofNat] at hl
  have hw := pair_cost hn h₃ hq hne
  apply with_saving hk' hu hn h₃ 0 (by simpa using divides hk' hn ht)
  push_cast
  unfold weight at hw
  split at hw <;> linarith only [hw, hl, log_two_bounds.1]

end Brocard.Draft.ConditionalHeight.Traces
