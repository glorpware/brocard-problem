import Mathlib

/-!
Claim C10.52. If t S − t² J ≤ U b for every positive dilation,
the signed autocorrelation ratio is at most U.

Uncompiled draft. Optimizes the dilation exactly, assuming the scaled
inequality for positive mass, norm and absolute moment.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

/-- Test the vertex of the concave quadratic. -/
theorem ratio_of_dilations {S J b U : ℝ} (hS : 0 < S) (hJ : 0 < J) (hb : 0 < b)
    (h : ∀ t : ℝ, 0 < t → t * S - t ^ 2 * J ≤ U * b) :
    S ^ 2 / (4 * b * J) ≤ U := by
  have hv := h (S / (2 * J)) (by positivity)
  have he : S / (2 * J) * S - (S / (2 * J)) ^ 2 * J = S ^ 2 / (4 * J) := by
    field_simp
    <;> ring
  rw [he, div_le_iff₀ (by positivity)] at hv
  rw [div_le_iff₀ (by positivity)]
  nlinarith only [hv]

end Brocard.Draft.Kernel
