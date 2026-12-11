import Mathlib

/-!
# DRAFT / UNBUILT: auxiliary scalar consequence of a packing inequality

This standalone source has not been compiled with the repository's pinned
Lean v4.24.0 toolchain, which was unavailable in the authoring environment.
It only rearranges an assumed scalar inequality. It does not formalize the
weighted sign Gram construction, the factorial arithmetic, or the Brown-count
argument. It is intentionally outside the registered `Brocard/` modules.
-/

namespace WeightedSignPackingDraft

/-- Auxiliary scalar statement; DRAFT / UNBUILT. -/
theorem scalar_bound {K M W E : ℝ}
    (hK : 0 < K) (hEW : E < W)
    (hpack : K ^ 2 * W ≤ K * M + K * (K - 1) * E) :
    K ≤ (M - E) / (W - E) := by
  have hmul : K * (K * (W - E)) ≤ K * (M - E) := by
    nlinarith [hpack]
  have hcancel : K * (W - E) ≤ M - E :=
    (mul_le_mul_left hK).mp hmul
  exact (le_div_iff₀ (sub_pos.mpr hEW)).mpr hcancel

/-- The zero case separated from the same scalar bound; DRAFT / UNBUILT. -/
theorem nat_zero_or_bound (K : ℕ) {M W E : ℝ}
    (hEW : E < W)
    (hpack : (K : ℝ) ^ 2 * W ≤
      (K : ℝ) * M + (K : ℝ) * ((K : ℝ) - 1) * E) :
    K = 0 ∨ (K : ℝ) ≤ (M - E) / (W - E) := by
  by_cases hK : K = 0
  · exact Or.inl hK
  · right
    have hKpos : (0 : ℝ) < (K : ℝ) := by
      exact_mod_cast (Nat.pos_of_ne_zero hK)
    exact scalar_bound hKpos hEW hpack

end WeightedSignPackingDraft
