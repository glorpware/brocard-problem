import Mathlib

/-!
Claim B8.143. A common fractional sign on a reserve of sufficient
weight cancels the imbalance exactly. Its effect on each row is
to subtract that row's mean on the reserve from each earlier
coefficient.

Uncompiled draft. The rounding and final window estimates are
separate steps.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

theorem reserve_shift {ι : Type*} (s r : Finset ι) (b ε c : ι → ℝ)
    (hpos : 0 < ∑ i ∈ r, b i) (h : |∑ i ∈ s, b i * ε i| ≤ ∑ i ∈ r, b i) :
    let X := ∑ i ∈ s, b i * ε i
    let W := ∑ i ∈ r, b i
    let t := -X / W
    let d := (∑ i ∈ r, c i * b i) / W
    |t| ≤ 1 ∧ X + t * W = 0 ∧
      (∑ i ∈ s, c i * (b i * ε i)) + (∑ i ∈ r, t * (c i * b i)) =
      ∑ i ∈ s, (c i - d) * (b i * ε i) := by
  intro X W t d
  change 0 < W at hpos
  change |X| ≤ W at h
  refine ⟨?_, ?_, ?_⟩
  · dsimp only [t]
    rw [abs_div, abs_neg, abs_of_pos hpos, div_le_iff₀ hpos, one_mul]
    exact h
  · dsimp only [t]
    rw [div_mul_cancel₀ _ hpos.ne', add_neg_cancel]
  · simp only [sub_mul, sum_sub_distrib, ← mul_sum]
    change _ + t * (∑ i ∈ r, c i * b i) = _ - d * X
    dsimp only [t, d]
    ring

end Brocard.Draft.Cover
