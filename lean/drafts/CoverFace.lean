import Mathlib

/-!
Claim B8.140. A nonzero direction supported on the interior
coordinates can be followed until the first face of the cube.
No coordinate leaves the cube at that step.

Uncompiled draft. The direction will be a dependence of the free columns.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

private noncomputable def reach (x v : ℝ) : ℝ :=
  if 0 < v then (1 - x) / v else (1 + x) / (-v)

private theorem reach_spec {x v : ℝ} (hx : |x| < 1) (hv : v ≠ 0) :
    0 < reach x v ∧ |x + reach x v * v| = 1 ∧
      ∀ t : ℝ, 0 ≤ t → t ≤ reach x v → |x + t * v| ≤ 1 := by
  obtain ⟨hl, hu⟩ := abs_lt.mp hx
  rcases lt_or_gt_of_ne hv with h | h
  · rw [reach, if_neg (not_lt.mpr h.le)]
    have e : (1 + x) / (-v) * v = -(1 + x) := by
      rw [div_neg_eq_neg_div, neg_mul, div_mul_cancel₀ _ hv]
    refine ⟨div_pos (by linarith only [hl]) (by linarith only [h]), ?_, ?_⟩
    · rw [e, show x + -(1 + x) = -1 by ring, abs_neg, abs_one]
    · intro t ht ht'
      have hm := mul_le_mul_of_nonpos_right ht' h.le
      rw [e] at hm
      exact abs_le.mpr ⟨by linarith only [hm],
        by linarith only [hu, mul_nonpos_of_nonneg_of_nonpos ht h.le]⟩
  · rw [reach, if_pos h]
    have e : (1 - x) / v * v = 1 - x := div_mul_cancel₀ _ hv
    refine ⟨div_pos (sub_pos.mpr hu) h, ?_, ?_⟩
    · rw [e, show x + (1 - x) = 1 by ring, abs_one]
    · intro t ht ht'
      have hm := mul_le_mul_of_nonneg_right ht' h.le
      rw [e] at hm
      exact abs_le.mpr ⟨by linarith only [hl, mul_nonneg ht h.le], by linarith only [hm]⟩

theorem first_face {ι : Type*} (s : Finset ι) (x v : ι → ℝ)
    (hx : ∀ i ∈ s, |x i| < 1) (hv : ∃ i ∈ s, v i ≠ 0) :
    ∃ t : ℝ, 0 < t ∧ (∀ i ∈ s, |x i + t * v i| ≤ 1) ∧
      ∃ i ∈ s, |x i + t * v i| = 1 := by
  classical
  let S := s.filter fun i => v i ≠ 0
  have hs : S.Nonempty := by
    obtain ⟨i, hi, hi'⟩ := hv
    exact ⟨i, mem_filter.mpr ⟨hi, hi'⟩⟩
  obtain ⟨i, hi, hmin⟩ := S.exists_min_image (fun j => reach (x j) (v j)) hs
  obtain ⟨his, hvi⟩ := mem_filter.mp hi
  obtain ⟨hp, he, _⟩ := reach_spec (hx i his) hvi
  refine ⟨_, hp, ?_, i, his, he⟩
  intro j hj
  by_cases hvj : v j = 0
  · simpa [hvj] using (hx j hj).le
  exact (reach_spec (hx j hj) hvj).2.2 _ hp.le (hmin j (mem_filter.mpr ⟨hj, hvj⟩))

end Brocard.Draft.Cover
