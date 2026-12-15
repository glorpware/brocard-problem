import drafts.CoverReflection

/-!
Claim B8.135. On the full cube of signs in precision order, at
most twice as many assignments pass a trimmed test as pass the
untrimmed one. Both tests use the same strict threshold.

Uncompiled draft. Fixed sign guesses may be absorbed into the input
weights. The comparison of lists is a separate counting argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {n : ℕ}

/-- Negate just the suffix beginning at k. -/
private def turn (k : ℕ) (ω : Fin n → Bool) (i : Fin n) : Bool :=
  if i.val < k then ω i else !(ω i)

/-- Signed weight, extended by zero past the end of the array. -/
noncomputable def term (b : ℕ → ℝ) (ω : Fin n → Bool) (i : ℕ) : ℝ :=
  if h : i < n then if ω ⟨i, h⟩ then b i else -b i else 0

private theorem turn_keeps (b : ℕ → ℝ) (k : ℕ) (ω : Fin n → Bool) (j : ℕ) (hj : j ≤ k) :
    (∑ i ∈ range j, term b (turn k ω) i) = ∑ i ∈ range j, term b ω i := by
  apply sum_congr rfl
  intro i hi
  have hk : i < k := (mem_range.mp hi).trans_le hj
  simp [term, turn, hk]

private theorem turn_end (b : ℕ → ℝ) (k : ℕ) (hk : k ≤ n) (ω : Fin n → Bool) :
    (∑ i ∈ range n, term b (turn k ω) i) =
      2 * (∑ i ∈ range k, term b ω i) - ∑ i ∈ range n, term b ω i := by
  have hs : (∑ i ∈ Ico k n, term b (turn k ω) i) = -∑ i ∈ Ico k n, term b ω i := by
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro i hi
    obtain ⟨h, h'⟩ := mem_Ico.mp hi
    simp only [term, dif_pos h', turn, if_neg (not_lt.mpr h)]
    cases ω ⟨i, h'⟩ <;> simp
  rw [← sum_range_add_sum_Ico (term b (turn k ω)) hk,
    ← sum_range_add_sum_Ico (term b ω) hk, turn_keeps b k ω k le_rfl, hs]
  ring

theorem trimmed_count (b r : ℕ → ℝ) (hr : Antitone r) (h₀ : r 0 ≤ 1) (hn : 0 ≤ r n)
    (u : ℝ) :
    ((univ : Finset (Fin n → Bool)).filter fun ω =>
      u < |∑ i ∈ range n, r i * term b ω i|).card ≤
    2 * ((univ : Finset (Fin n → Bool)).filter fun ω =>
      u < |∑ i ∈ range n, term b ω i|).card := by
  classical
  refine reflect_hits univ (fun ω j => ∑ i ∈ range j, term b ω i) turn
    (fun _ _ _ _ => mem_univ _) ?_ (fun k _ ω j hj => turn_keeps b k ω j hj)
    (turn_end b) _ (filter_subset _ _) ?_
  · intro k _ ω
    funext i
    by_cases h : i.val < k <;> simp [turn, h]
  · intro ω hω
    exact prefix_hit _ r hr n h₀ hn (mem_filter.mp hω).2

end Brocard.Draft.Cover
