import Mathlib

/-!
Claim N4.18: termwise bound for the deterministic conditional coupling.

Draft only, unbuilt and unaudited. This is not a formalization of
the quotient factorization, probability coupling or limit theorems.
-/

namespace Brocard.GcdJoint

theorem weight_loss (b c s : ℝ) (h : c ≤ b) (hs : |s| ≤ 1) :
    |b * s - c * s| ≤ b - c := by
  have hn : 0 ≤ b - c := sub_nonneg.mpr h
  rw [← sub_mul, abs_mul, abs_of_nonneg hn]
  calc
    (b - c) * |s| ≤ (b - c) * 1 := mul_le_mul_of_nonneg_left hs hn
    _ = b - c := mul_one _

end Brocard.GcdJoint
