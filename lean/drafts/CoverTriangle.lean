import Mathlib

/-!
Claim B8.142. If two centered coordinates on the vertices of a
triangle each have range at most 2w, some common vertex has both
coordinates of magnitude at most w. This works for any finite
support with nonnegative weights of positive total mass.

Uncompiled draft. The values are deviations from the means. The
two choices of a triangle are supplied by the square in the text.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {ι : Type*} {s : Finset ι} {w : ℝ}

private theorem choose_side (f : ι → ℝ)
    (hf : ∀ i ∈ s, ∀ j ∈ s, f i - f j ≤ 2 * w) :
    ∃ a : ℝ, ∀ i ∈ s, -w ≤ a * f i ∧ (w < |f i| → w < a * f i) := by
  by_cases h : ∃ j ∈ s, w < f j
  · obtain ⟨j, hj, hj'⟩ := h
    refine ⟨1, fun i hi => ?_⟩
    have hb : -w ≤ f i := by linarith only [hf j hj i hi, hj']
    rw [one_mul]
    exact ⟨hb, fun ht => (lt_abs.mp ht).resolve_right (by linarith only [hb])⟩
  · refine ⟨-1, fun i hi => ?_⟩
    have hb : f i ≤ w := le_of_not_gt fun ht => h ⟨i, hi, ht⟩
    rw [neg_one_mul]
    exact ⟨neg_le_neg hb, fun ht => (lt_abs.mp ht).resolve_left (not_lt.mpr hb)⟩

theorem common_vertex (p f g : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hp' : ∃ i ∈ s, 0 < p i)
    (hf : ∀ i ∈ s, ∀ j ∈ s, f i - f j ≤ 2 * w)
    (hg : ∀ i ∈ s, ∀ j ∈ s, g i - g j ≤ 2 * w)
    (hf' : ∑ i ∈ s, p i * f i = 0) (hg' : ∑ i ∈ s, p i * g i = 0) :
    ∃ i ∈ s, |f i| ≤ w ∧ |g i| ≤ w := by
  obtain ⟨a, ha⟩ := choose_side f hf
  obtain ⟨b, hb⟩ := choose_side g hg
  by_contra hn
  have hpos : ∀ i ∈ s, 0 < a * f i + b * g i := by
    intro i hi
    by_cases h : |f i| ≤ w
    · have h' : w < |g i| := lt_of_not_ge fun h'' => hn ⟨i, hi, h, h''⟩
      linarith only [(ha i hi).1, (hb i hi).2 h']
    · linarith only [(ha i hi).2 (not_le.mp h), (hb i hi).1]
  obtain ⟨i, hi, hi'⟩ := hp'
  have h : 0 < ∑ j ∈ s, p j * (a * f j + b * g j) :=
    sum_pos' (fun j hj => mul_nonneg (hp j hj) (hpos j hj).le) ⟨i, hi, mul_pos hi' (hpos i hi)⟩
  have hzero : ∑ j ∈ s, p j * (a * f j + b * g j) = 0 := by
    calc
      _ = a * (∑ j ∈ s, p j * f j) + b * (∑ j ∈ s, p j * g j) := by
        rw [mul_sum, mul_sum, ← sum_add_distrib]
        exact sum_congr rfl fun _ _ => by ring
      _ = 0 := by rw [hf', hg', mul_zero, mul_zero, add_zero]
  exact (ne_of_gt h) hzero

end Brocard.Draft.Cover
