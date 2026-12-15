import Mathlib

/-!
Claim B8.148. On a common unit vector, shorten each row to give
the same positive projection. The absolute pair bounds persist.

Uncompiled draft. The independent choice of scale includes reversing
a row. Prime weight and asymptotic estimates are separate inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open scoped InnerProductSpace

theorem shorten_projection {ι V : Type*} [NormedAddCommGroup V]
    [InnerProductSpace ℝ V] (z : ι → V) (v : V) {a : ℝ}
    (ha : 0 < a) (hp : ∀ i, a ≤ |⟪z i, v⟫_ℝ|) :
    ∃ y : ι → V, (∀ i, ⟪y i, v⟫_ℝ = a) ∧
      ∀ i j, |⟪y i, y j⟫_ℝ| ≤ |⟪z i, z j⟫_ℝ| := by
  let c (i : ι) := a / ⟪z i, v⟫_ℝ
  have hpos (i : ι) := ha.trans_le (hp i)
  have hle (i : ι) : |c i| ≤ 1 := by
    dsimp only [c]
    rw [abs_div, abs_of_pos ha]
    exact (div_le_one (hpos i)).mpr (hp i)
  refine ⟨fun i => c i • z i, ?_, ?_⟩
  · intro i
    rw [real_inner_smul_left]
    exact div_mul_cancel₀ a (abs_pos.mp (hpos i))
  · intro i j
    rw [real_inner_smul_left, real_inner_smul_right, abs_mul, abs_mul]
    calc
      _ ≤ 1 * (1 * |⟪z i, z j⟫_ℝ|) :=
        mul_le_mul (hle i)
          (mul_le_mul_of_nonneg_right (hle j) (abs_nonneg _))
          (mul_nonneg (abs_nonneg _) (abs_nonneg _)) zero_le_one
      _ = _ := by simp

end Brocard.Draft.Support
