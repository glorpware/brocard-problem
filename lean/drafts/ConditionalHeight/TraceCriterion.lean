-- --- Imports --- --

import drafts.ConditionalHeight.Envelope

/-!
Claim E8.15. H implies the integer trace inequality (T). Conversely,
(T) implies H if every prime admits a jet with unit value at that prime.

Uncompiled draft. This uses (T) in logarithmic form, with the prime
weights combined in cost. A witness for NormalizedJets is separate.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

open Real Finset

-- --- Removing the local quantifiers --- --

----------------------------------------------------------------
/-- The logarithm of (T), with exactly the trace cutoff, correction and prime cost of H. -/
def ArithmeticCriterion : Prop :=
  ∀ k : ℕ, 2 ^ 36 ≤ k → ¬4 ∣ k → 5 ≤ (disc k).factorization 3 →
    7 * log (A k) - 2 * cost (A k) - 21 * log 3 ≤ 10 * log k + 90

variable {k N : ℕ}

----------------------------------------------------------------
/-- Transfer the hypothesis at three to the canonical assignment. -/
private theorem three_A (hk : 2 < k) (hd : ¬4 ∣ k) (h₃ : 5 ≤ (disc k).factorization 3) :
    5 ≤ (A k).factorization 3 := by
  rwa [A_odd hk hd (by decide : 3 ≠ 2)]

----------------------------------------------------------------
/-- A violation of (T) would violate H without any normalized jet hypothesis. -/
theorem arithmetic_of_height (H : Height) : ArithmeticCriterion := by
  intro k hl hd h₃
  have hk : 2 < k := by omega
  have ha := A_pos hk hd
  have ht := three_A hk hd h₃
  have h := H k (A k) hl ha ht (canonical_tests hk hd)
  rw [sum_gain ha ht] at h
  linarith

----------------------------------------------------------------
/-- Sum on a common support by filling the gaps with zero, retaining all negative gains. -/
private theorem extend_sum (hk : 2 < k) (hd : N ∣ disc k) :
    (∑ p ∈ N.primeFactors, gain p (N.factorization p) * log p) =
      ∑ p ∈ (disc k).primeFactors, gain p (N.factorization p) * log p := by
  refine sum_subset (Nat.primeFactors_mono hd (disc_pos hk).ne') ?_
  intro p _ hp
  have he : N.factorization p = 0 := by
    by_contra h
    exact hp (Finsupp.mem_support_iff.mpr h)
  simp [he, gain]

----------------------------------------------------------------
/-- Comparing on the common support keeps the direction of the bound. -/
theorem bound_of_canonical (hj : NormalizedJets) (hk : 2 < k) (hn : 0 < N)
    (h₃ : 5 ≤ N.factorization 3) (ht : Tests k N) (ha : Bound k (A k)) : Bound k N := by
  have hd := admissible hj hk ht
  have hd' : A k ∣ disc k := ⟨2 ^ discard k, (disc_eq hk hd).trans (mul_comm _ _)⟩
  rw [Bound, extend_sum hk hd'] at ha
  rw [Bound, extend_sum hk (divides hk hn ht)]
  refine le_trans (sum_le_sum ?_) ha
  intro p hp
  have hprime := Nat.prime_of_mem_primeFactors hp
  have hl : 0 ≤ log p := log_nonneg (by exact_mod_cast hprime.one_le)
  exact mul_le_mul_of_nonneg_right (gain_limit hj hk ht h₃ hprime) hl

----------------------------------------------------------------
/-- Supply one normalized jet per prime to recover every assignment in H. -/
theorem height_of_arithmetic (hj : NormalizedJets) (T : ArithmeticCriterion) : Height := by
  intro k N hl hn h₃ ht
  have hk : 2 < k := by omega
  have hd := admissible hj hk ht
  have h₃' : 5 ≤ (disc k).factorization 3 :=
    h₃.trans ((Nat.factorization_le_iff_dvd hn.ne' (disc_pos hk).ne').mpr (divides hk hn ht) 3)
  apply bound_of_canonical hj hk hn h₃ ht
  rw [Bound, sum_gain (A_pos hk hd) (three_A hk hd h₃')]
  linarith only [T k hl hd h₃']

----------------------------------------------------------------
/-- The normalized jet hypothesis is needed only in the reverse implication. -/
theorem height_iff_arithmetic (hj : NormalizedJets) : Height ↔ ArithmeticCriterion :=
  ⟨arithmetic_of_height, height_of_arithmetic hj⟩

end Brocard.Draft.ConditionalHeight.Traces
