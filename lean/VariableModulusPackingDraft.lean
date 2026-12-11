import Mathlib

/-!
# Variable-modulus packing scalar draft

UNBUILT. Only the scalar consequence of the ordered-distance upper bound
is attempted here; no arithmetic or Fourier theorem is formalized.
-/
namespace VariableModulusPackingDraft

theorem scalar_window_bound {K w m D : ℝ} (hK : 0 < K)
    (hden : 0 < w - D / 2)
    (hpack : K ^ 2 * w ≤ K * m + K ^ 2 * D / 2) :
    K ≤ m / (w - D / 2) := by
  apply (le_div_iff₀ hden).2
  by_contra! h
  have hp : 0 < K * (K * (w - D / 2) - m) :=
    mul_pos hK (sub_pos.mpr h)
  nlinarith [hp]

end VariableModulusPackingDraft
