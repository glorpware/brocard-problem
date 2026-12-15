import Mathlib

/-!
Claim B8.132. A single band of groups with products one and bounded
logarithmic costs can reduce an excess to less than the largest allowed
step, preserving the product in the residue group.

Uncompiled draft. The existence and sizes of the groups, and the
asymptotic choice of the bands, are separate inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

private theorem stop_before {α : Type*} (w : α → ℝ) (xs : List α) {C A : ℝ}
    (ha : 0 ≤ A) (hc : 0 < C) (hb : ∀ i ∈ xs, w i ≤ C)
    (ht : A ≤ (xs.map w).sum) :
    ∃ P Q : List α, xs = P ++ Q ∧ (P.map w).sum ≤ A ∧ A - (P.map w).sum < C := by
  induction xs generalizing A with
  | nil =>
    simp only [List.map_nil, List.sum_nil] at ht
    exact ⟨[], [], rfl, ha, by simp [le_antisymm ht ha, hc]⟩
  | cons i xs ih =>
    by_cases hi : w i ≤ A
    · have ht' : A - w i ≤ (xs.map w).sum := by
        rw [List.map_cons, List.sum_cons] at ht
        linarith only [ht]
      obtain ⟨P, Q, h, hl, hu⟩ := ih (sub_nonneg.mpr hi)
        (fun j hj => hb j (List.mem_cons_of_mem i hj)) ht'
      refine ⟨i :: P, Q, congrArg (List.cons i) h, ?_, ?_⟩
      · rw [List.map_cons, List.sum_cons]; linarith only [hl]
      · rw [List.map_cons, List.sum_cons]; linarith only [hu]
    · have h := hb i (by simp)
      exact ⟨[], i :: xs, rfl, ha, by simp; linarith only [h, not_le.mp hi]⟩

/-- Group costs w include the factor two from changing sides. -/
theorem tune_band {α G : Type*} [Monoid G] (w : α → ℝ) (g : α → G)
    (xs : List α) {C A : ℝ} (ha : 0 ≤ A) (hc : 0 < C)
    (hb : ∀ i ∈ xs, w i ≤ C) (hg : ∀ i ∈ xs, g i = 1)
    (ht : A ≤ (xs.map w).sum) :
    ∃ P Q : List α, xs = P ++ Q ∧ (P.map g).prod = 1 ∧
      0 ≤ A - (P.map w).sum ∧ A - (P.map w).sum < C := by
  obtain ⟨P, Q, h, hl, hu⟩ := stop_before w xs ha hc hb ht
  refine ⟨P, Q, h, ?_, sub_nonneg.mpr hl, hu⟩
  apply List.prod_eq_one
  intro a had
  obtain ⟨i, hi, rfl⟩ := List.mem_map.mp had
  exact hg i (by rw [h]; exact List.mem_append.mpr (Or.inl hi))

end Brocard.Draft.Support
