import drafts.CoverInterior

/-!
Claims B8.140 and B8.141. Rounding a combination of columns in the unit box
to signs costs at most the sum of the norms on some subset of
at most q columns, for q the dimension of the ambient space.

Uncompiled draft. For q rows take the maximum norm on Fin q → ℝ.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {ι V : Type*} [Fintype ι] [NormedAddCommGroup V] [NormedSpace ℝ V]

private theorem nearest_error {x : ℝ} (hx : |x| ≤ 1) :
    |(if 0 ≤ x then (1 : ℝ) else -1) - x| = 1 - |x| := by
  by_cases h : 0 ≤ x
  · rw [if_pos h, abs_of_nonneg h, abs_of_nonneg (sub_nonneg.mpr (abs_le.mp hx).2)]
  · have h' := (not_le.mp h).le
    rw [if_neg h, abs_of_nonpos h', abs_of_nonpos (sub_nonpos.mpr (abs_le.mp hx).1)]
    ring

theorem nearest_bound (A : ι → V) (y : ι → ℝ) (hy : ∀ i, |y i| ≤ 1) :
    ∃ ε : ι → ℝ, (∀ i, |ε i| = 1) ∧
      ‖(∑ i, ε i • A i) - ∑ i, y i • A i‖ ≤
        ∑ i ∈ univ.filter (fun i => |y i| < 1), (1 - |y i|) * ‖A i‖ := by
  classical
  let ε := fun i => if 0 ≤ y i then (1 : ℝ) else -1
  refine ⟨ε, fun i => ?_, ?_⟩
  · by_cases hi : 0 ≤ y i <;> simp [ε, hi]
  rw [← sum_sub_distrib]
  refine (norm_sum_le _ _).trans ?_
  have h : (∑ i, ‖ε i • A i - y i • A i‖) = ∑ i, (1 - |y i|) * ‖A i‖ := by
    apply sum_congr rfl
    intro i _
    rw [← sub_smul, norm_smul, Real.norm_eq_abs]
    exact congrArg (fun a => a * ‖A i‖) (nearest_error (hy i))
  rw [h]
  apply le_of_eq
  symm
  apply sum_subset (filter_subset _ _)
  intro i hi hn
  have he := le_antisymm (hy i) (le_of_not_gt fun h => hn (mem_filter.mpr ⟨hi, h⟩))
  rw [he, sub_self, zero_mul]

theorem round_columns [Module.Finite ℝ V] (A : ι → V) (x : ι → ℝ) (hx : ∀ i, |x i| ≤ 1) :
    ∃ (ε : ι → ℝ) (s : Finset ι), (∀ i, |ε i| = 1) ∧ s.card ≤ Module.finrank ℝ V ∧
      ‖(∑ i, ε i • A i) - ∑ i, x i • A i‖ ≤ ∑ i ∈ s, ‖A i‖ := by
  obtain ⟨y, hy, he, hc⟩ := few_interior A x hx
  obtain ⟨ε, hε, h⟩ := nearest_bound A y hy
  rw [he] at h
  refine ⟨ε, _, hε, hc, h.trans ?_⟩
  exact sum_le_sum fun i _ =>
    mul_le_of_le_one_left (norm_nonneg _) (sub_le_self _ (abs_nonneg (y i)))

end Brocard.Draft.Cover
