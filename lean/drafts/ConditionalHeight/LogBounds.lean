-- --- Imports --- --

import Mathlib

/-!
Claim E8.10. The logarithms of 2, 3, 5 and 100000 satisfy the rational bounds
used in the conditional classification.

Uncompiled draft. Use Mathlib's bounds for log 2 and the tangent inequality at
3^12 / 2^19 and 5^3 / 2^7 and their reciprocals.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open Real

-- --- Rational logarithm bounds --- --

----------------------------------------------------------------
/-- Enlarge Mathlib's log 2 interval outwards. -/
theorem log_two_bounds : 0.69 < log 2 ∧ log 2 < 0.694 := by
  constructor <;> linarith only [log_two_gt_d9, log_two_lt_d9]

----------------------------------------------------------------
/-- Compare 3^12 with 2^19 in both directions. -/
theorem log_three_bounds : 1.09 < log 3 ∧ log 3 < 1.10 := by
  have h := log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 3 ^ 12 / 2 ^ 19)
  have h' := log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2 ^ 19 / 3 ^ 12)
  rw [log_div (by norm_num) (by norm_num), log_pow, log_pow] at h h'
  norm_num at h h'
  constructor <;> linarith only [h, h', log_two_gt_d9, log_two_lt_d9]

----------------------------------------------------------------
/-- Compare 5^3 with 2^7 in both directions. -/
theorem log_five_bounds : 1.60 < log 5 ∧ log 5 < 1.62 := by
  have h := log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 5 ^ 3 / 2 ^ 7)
  have h' := log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2 ^ 7 / 5 ^ 3)
  rw [log_div (by norm_num) (by norm_num), log_pow, log_pow] at h h'
  norm_num at h h'
  constructor <;> linarith only [h, h', log_two_gt_d9, log_two_lt_d9]

----------------------------------------------------------------
/-- Write the cutoff as the fifth power of ten. -/
theorem log_cutoff : 11.45 < log 100000 ∧ log 100000 < 12 := by
  have h : log 100000 = 5 * (log 2 + log 5) := by
    rw [show (100000 : ℝ) = (2 * 5) ^ 5 by norm_num, log_pow,
      log_mul (by norm_num) (by norm_num), Nat.cast_ofNat]
  constructor <;> linarith only [h, log_five_bounds.1, log_five_bounds.2,
    log_two_gt_d9, log_two_lt_d9]

end Brocard.Draft.ConditionalHeight
