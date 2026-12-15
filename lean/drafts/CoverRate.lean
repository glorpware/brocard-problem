import Mathlib

/-!
Claim B8.138. If the hit sets cover a nonempty family and each
covers at most the fraction A exp(−I), the logarithm of their
number is at least I − log A.

Uncompiled draft. The analytic bound for each intersection is an
input. Its larger modulus range requires Dirichlet GRH.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset Real

theorem rate_from_cover {Ω : Type*} {q : ℕ} (T : Finset Ω) (hit : Fin q → Finset Ω)
    (ht : T.Nonempty) (hc : ∀ x ∈ T, ∃ i, x ∈ hit i) {A I : ℝ} (ha : 0 < A)
    (hm : ∀ i, ((hit i).card : ℝ) ≤ A * exp (-I) * T.card) :
    I - log A ≤ log (q : ℝ) := by
  classical
  have hs : T ⊆ univ.biUnion hit := by
    intro x hx
    obtain ⟨i, hi⟩ := hc x hx
    exact mem_biUnion.mpr ⟨i, mem_univ _, hi⟩
  have h : (T.card : ℝ) ≤ q * (A * exp (-I) * T.card) := by
    have h₁ : T.card ≤ ∑ i, (hit i).card := (card_le_card hs).trans card_biUnion_le
    calc
      _ ≤ ∑ i, ((hit i).card : ℝ) := by exact_mod_cast h₁
      _ ≤ ∑ _i : Fin q, A * exp (-I) * (T.card : ℝ) := sum_le_sum fun i _ => hm i
      _ = _ := by simp
  have hp : 0 < (T.card : ℝ) := by exact_mod_cast card_pos.mpr ht
  have h₂ : 1 ≤ (q : ℝ) * (A * exp (-I)) := by
    apply le_of_mul_le_mul_right _ hp
    rw [one_mul, mul_assoc]
    exact h
  have hq : 0 < (q : ℝ) := by
    obtain ⟨x, hx⟩ := ht
    obtain ⟨i, _⟩ := hc x hx
    exact_mod_cast Nat.lt_of_le_of_lt (Nat.zero_le i.val) i.isLt
  have h₃ := log_le_log zero_lt_one h₂
  rw [log_one, log_mul hq.ne' (by positivity), log_mul ha.ne' (exp_pos _).ne', log_exp] at h₃
  linarith only [h₃]

end Brocard.Draft.Cover
