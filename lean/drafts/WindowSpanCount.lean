import Mathlib

/-!
Claim W1.17. Order k hits in a window of span H. Among the spans
from hit i to hit i+u at most ⌊uH/(D+1)⌋ exceed an integer D, and
none exceed H. At least k−u−w starting ranks survive the cut. For
strictly increasing hits and u = 2 or 3 these give distinct triples.

Uncompiled draft. Positions are offsets from the start of the window,
extended monotonically past the final hit. Only the first k are used.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

private theorem span_sum {k u H : ℕ} (x : ℕ → ℕ) (hm : Monotone x)
    (hx : ∀ i < k, x i ≤ H) :
    ∑ i ∈ range (k - u), (x (u + i) - x i) ≤ u * H := by
  by_cases hu : u ≤ k
  · let c := k - u
    have hc : u + c = k := by dsimp [c]; omega
    have ht : (∑ i ∈ range c, (x (u + i) - x i)) + (∑ i ∈ range c, x i) =
        ∑ i ∈ range c, x (u + i) := by
      rw [← sum_add_distrib]
      exact sum_congr rfl fun i _ => Nat.sub_add_cancel (hm (by omega : i ≤ u + i))
    have hb : ∑ i ∈ range u, x (c + i) ≤ u * H := by
      calc
        _ ≤ ∑ _i ∈ range u, H := by
          refine sum_le_sum fun i hi => hx _ ?_
          have := mem_range.mp hi
          omega
        _ = _ := by simp
    have ht₁ := sum_range_add x u c
    have ht₂ := sum_range_add x c u
    rw [add_comm c u] at ht₂
    change ∑ i ∈ range c, (x (u + i) - x i) ≤ u * H
    omega
  · simp [Nat.sub_eq_zero_of_le (by omega : k ≤ u)]

/-- The selected short spans have distinct starting ranks. -/
theorem short_span_count {k H : ℕ} (u D : ℕ) (x : ℕ → ℕ)
    (hm : Monotone x) (hx : ∀ i < k, x i ≤ H) :
    k - u - (if D = H then 0 else u * H / (D + 1)) ≤
      ((range (k - u)).filter fun i => x (u + i) - x i ≤ D).card := by
  let S := range (k - u)
  let d := fun i => x (u + i) - x i
  have hc := filter_card_add_filter_neg_card_eq_card (s := S) (fun i => d i ≤ D)
  have hs : S.card = k - u := card_range _
  let T := S.filter fun i => ¬ d i ≤ D
  have ht : T.card ≤ (if D = H then 0 else u * H / (D + 1)) := by
    split
    · rename_i he
      have hempty : T = ∅ := by
        apply eq_empty_of_forall_notMem
        intro i hi
        obtain ⟨hi, hlt⟩ := mem_filter.mp hi
        have hi' : i < k - u := mem_range.mp hi
        have hb := hx (u + i) (by omega)
        exact hlt (by dsimp only [d]; omega)
      simp [hempty]
    · apply (Nat.le_div_iff_mul_le (by omega : 0 < D + 1)).mpr
      calc
        T.card * (D + 1) = ∑ _i ∈ T, (D + 1) := by simp
        _ ≤ ∑ i ∈ T, d i := by
          refine sum_le_sum fun i hi => ?_
          exact Nat.succ_le_of_lt (lt_of_not_ge (mem_filter.mp hi).2)
        _ ≤ ∑ i ∈ S, d i := sum_le_sum_of_subset (filter_subset _ _)
        _ ≤ _ := span_sum x hm hx
  change k - u - _ ≤ (S.filter fun i => d i ≤ D).card
  dsimp only [T] at ht
  omega

end Brocard.Draft.FactorialGaps
