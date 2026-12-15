import Mathlib

/-!
Claim B8.114. With K charged entries before a fixed cutoff, the least
cost comes from the last K positions there. Every uncharged position
after the cutoff can be used.

Uncompiled draft. Indices start at zero. The two sets in the theorem
represent the charged and uncharged parts after ordering by weight.
Selections of fewer than K blocks give a nonpositive value separately.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem best_tail_at_cut {K s L : ℕ} (w : ℕ → ℝ)
    (hw : Antitone w) (hp : ∀ i, 0 ≤ w i)
    (C P : Finset ℕ) (hC : C ⊆ range (s + K)) (hc : C.card = K)
    (hP : P ⊆ Ico (s + K) L) (hL : s + K ≤ L) :
    (∑ i ∈ P, w i) - (∑ i ∈ C, w i) ≤
      2 * (∑ i ∈ Ico (s + K) L, w i) - (∑ i ∈ Ico s L, w i) := by
  let M := Ico s (s + K)
  have hM : M.card = K := by simp [M, Nat.card_Ico]
  have h₁ : ∑ i ∈ C ∩ M, (w i - w s) ≤ ∑ i ∈ C, (w i - w s) := by
    apply sum_le_sum_of_subset_of_nonneg Finset.inter_subset_left
    intro i hi hn
    have hu := mem_range.mp (hC hi)
    have hl : i ≤ s := by
      by_contra! h
      exact hn (mem_inter.mpr ⟨hi, mem_Ico.mpr ⟨h.le, hu⟩⟩)
    exact sub_nonneg.mpr (hw hl)
  have h₂ : ∑ i ∈ C ∩ M, (w s - w i) ≤ ∑ i ∈ M, (w s - w i) := by
    apply sum_le_sum_of_subset_of_nonneg Finset.inter_subset_right
    intro i hi _
    exact sub_nonneg.mpr (hw (mem_Ico.mp hi).1)
  simp only [sum_sub_distrib, sum_const, nsmul_eq_mul, hc, hM] at h₁ h₂
  have hcost : ∑ i ∈ M, w i ≤ ∑ i ∈ C, w i := by linarith only [h₁, h₂]
  have hgain : ∑ i ∈ P, w i ≤ ∑ i ∈ Ico (s + K) L, w i :=
    sum_le_sum_of_subset_of_nonneg hP (fun i _ _ => hp i)
  have hsplit : (∑ i ∈ M, w i) + (∑ i ∈ Ico (s + K) L, w i) =
      ∑ i ∈ Ico s L, w i := sum_Ico_consecutive w (by omega) hL
  linarith only [hcost, hgain, hsplit]

end Brocard.Draft.Support
