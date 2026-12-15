import Mathlib

/-!
Claim C10.59. The aligned weight log 2 + (log 3)/2 lies strictly
between 1.24245329 and 1.24245333.

Uncompiled draft. Uses Mathlib's bounds on log 2 and a fifteen-term
expansion of log (3/4) with an explicit remainder.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Real Finset

/-- An alternative short expansion for the constant in the cubic count. -/
theorem counting_log_bounds :
    1.24245329 < log 2 + log 3 / 2 ∧ log 2 + log 3 / 2 < 1.24245333 := by
  have h := Real.abs_log_sub_add_sum_range_le
    (show |(1 / 4 : ℝ)| < 1 by norm_num) 15
  rw [show (1 : ℝ) - 1 / 4 = 3 / 2 ^ 2 by norm_num,
    Real.log_div (by norm_num) (by norm_num), Real.log_pow] at h
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num at h
  have h' := abs_le.mp h
  constructor <;> linarith only [h'.1, h'.2, Real.log_two_lt_d9, Real.log_two_gt_d9]

end Brocard.Draft.Kernel
