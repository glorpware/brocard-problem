import Mathlib

/-!
Claim C10.52. Two real vector lists with equal Gram matrices in the
same finite-dimensional space are related by a linear isometry.

Uncompiled draft. Constructs the shift on the span via a right inverse and
extends it to the ambient space, including singular Gram matrices.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Matrix

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E] {ι : Type*} [Fintype ι]

/-- Matching all inner products allows dependent and empty families. -/
theorem exists_isometry_of_matching_gram (u v : ι → E)
    (h : Matrix.gram ℝ u = Matrix.gram ℝ v) :
    ∃ T : E →ₗᵢ[ℝ] E, ∀ i, T (u i) = v i := by
  classical
  let U := Fintype.linearCombination ℝ u
  let V := Fintype.linearCombination ℝ v
  have hn (x : ι → ℝ) : ‖V x‖ = ‖U x‖ := by
    rw [← sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _),
      ← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
    simp only [U, V, Fintype.linearCombination_apply,
      ← Matrix.star_dotProduct_gram_mulVec, h]
  obtain ⟨g, hg⟩ := U.rangeRestrict.exists_rightInverse_of_surjective U.range_rangeRestrict
  have hright (y : LinearMap.range U) : U (g y) = (y : E) :=
    congrArg Subtype.val (show U.rangeRestrict (g y) = y from LinearMap.congr_fun hg y)
  let L : LinearMap.range U →ₗᵢ[ℝ] E :=
    { toLinearMap := V.comp g
      norm_map' := by
        intro y
        change ‖V (g y)‖ = ‖(y : E)‖
        rw [hn, hright] }
  have hT (x : ι → ℝ) : L.extend (U x) = V x := by
    let y := U.rangeRestrict x
    change L.extend (y : E) = V x
    rw [LinearIsometry.extend_apply]
    change V (g y) = V x
    apply sub_eq_zero.mp
    rw [← map_sub, ← norm_eq_zero, hn, map_sub, hright]
    change ‖U x - U x‖ = 0
    simp
  refine ⟨L.extend, fun i => ?_⟩
  simpa [U, V, Fintype.linearCombination_apply_single] using hT (Pi.single i 1)

end Brocard.Draft.Kernel
