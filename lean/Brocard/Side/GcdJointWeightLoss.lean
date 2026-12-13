import Mathlib

/-!
Claim N4.18. For c ≤ b and |s| ≤ 1 the loss |bs − cs| is at most
b − c. This is the termwise estimate used in the conditional coupling.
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
