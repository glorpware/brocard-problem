import Mathlib

/-!
# Optimal packing cut identity — UNBUILT DRAFT

Only elementary scalar identities are attempted. This file does not
formalize integration, the cosine optimizer, or the Brown count.
-/
namespace OptimalPackingCutDraft

theorem cut_length {c x y : ℝ} (h : x ≤ y) :
    (x + c) - (y - x) + (c - y) = 2 * (c - |x - y|) := by
  rw [abs_of_nonpos (sub_nonpos.mpr h)]
  ring

theorem square_bound (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

end OptimalPackingCutDraft
