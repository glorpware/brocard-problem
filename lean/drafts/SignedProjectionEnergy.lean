import Mathlib

/-!
Claim B8.148, signed kernel step. The Gram test on the components
orthogonal to a common unit vector bounds the contribution of
the equal projections even when the kernel has negative entries.

Uncompiled draft. The positive semidefinite test is an input.
In the manuscript it follows by integrating a squared norm.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset
open scoped InnerProductSpace

theorem signed_projection_energy {ι V : Type*} [NormedAddCommGroup V]
    [InnerProductSpace ℝ V] (s : Finset ι) (z : ι → V) (v : V)
    (H : ι → ι → ℝ) {a : ℝ} (hv : ⟪v, v⟫_ℝ = 1)
    (hp : ∀ i ∈ s, ⟪z i, v⟫_ℝ = a)
    (hgram : ∀ y : ι → V, 0 ≤ ∑ i ∈ s, ∑ j ∈ s, H i j * ⟪y i, y j⟫_ℝ) :
    a ^ 2 * (∑ i ∈ s, ∑ j ∈ s, H i j) ≤
      ∑ i ∈ s, ∑ j ∈ s, H i j * ⟪z i, z j⟫_ℝ := by
  have hrev (j : ι) (hj : j ∈ s) : ⟪v, z j⟫_ℝ = a :=
    (real_inner_comm (z j) v).trans (hp j hj)
  apply sub_nonneg.mp
  refine le_trans (hgram fun i => z i - a • v) (le_of_eq ?_)
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine sum_congr rfl fun i hi => sum_congr rfl fun j hj => ?_
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_right,
    real_inner_smul_left, hp i hi, hrev j hj, hv]
  ring

end Brocard.Draft.Support
