import Mathlib

/-!
Scalar kernels for the final layered projective packing argument.
Unbuilt standalone draft: no claim of Lean verification of these kernels
or of the analytic theorem. This file is not imported by Brocard.lean.
-/
namespace Brocard.Analytic

theorem layer_square_tangent (K k : ℝ) :
    K ^ 2 - 2 * K * (K - k) ≤ k ^ 2 := by
  nlinarith [sq_nonneg (K - k)]

theorem clipped_depth_pair_lower (u v a b η : ℝ)
    (hu : 0 ≤ u) (hu1 : u ≤ 1) (ha : 0 ≤ a)
    (hv : u - η ≤ v) :
    min (2 * a) b - a * η ≤ a * (u + v) + b * (1 - u) := by
  have h1 : 0 ≤ a * (v - u + η) :=
    mul_nonneg ha (by linarith)
  have h2 : 0 ≤ (2 * a - min (2 * a) b) * u :=
    mul_nonneg (sub_nonneg.mpr (min_le_left _ _)) hu
  have h3 : 0 ≤ (b - min (2 * a) b) * (1 - u) :=
    mul_nonneg (sub_nonneg.mpr (min_le_right _ _)) (by linarith)
  nlinarith only [h1, h2, h3]

theorem projective_comparison_final (K U E V M L : ℝ)
    (hK : 0 < K)
    (hlo : (U + E) * K ^ 2 - (M + 2 * L) * K ≤ V)
    (hhi : V ≤ U * K ^ 2) :
    K * E ≤ M + 2 * L := by
  by_contra! hbad
  have hpos : 0 < K * (K * E - (M + 2 * L)) :=
    mul_pos hK (sub_pos.mpr hbad)
  nlinarith only [hpos, hlo, hhi]

end Brocard.Analytic
