import drafts.CountingLogBounds

/-!
Claim C10.61. For every ratio above 0.81073054 and at most 0.81075
the corresponding coefficient belongs to (0.532674, 0.532687).

Uncompiled draft. Numerical interval at a given ratio including the
supremum if it satisfies the two bounds. The grid ceiling is an input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

/-- The inequalities use opposite endpoints of both intervals. -/
theorem coefficient_interval {r : ℝ} (hl : 0.81073054 < r) (hu : r ≤ 0.81075) :
    0.532674 < 2 / (3 * (Real.log 2 + Real.log 3 / 2) ^ 2 * r) ∧
      2 / (3 * (Real.log 2 + Real.log 3 / 2) ^ 2 * r) < 0.532687 := by
  let c := Real.log 2 + Real.log 3 / 2
  have hc : 0 < c := lt_trans (by norm_num) counting_log_bounds.1
  have hr : 0 < r := lt_trans (by norm_num) hl
  have hd : 0 < 3 * c ^ 2 * r := by positivity
  have hlo : 3 * (1.24245329 : ℝ) ^ 2 * 0.81073054 ≤ 3 * c ^ 2 * r :=
    mul_le_mul (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by norm_num) counting_log_bounds.1.le 2) (by norm_num))
      hl.le (by norm_num) (by positivity)
  have hhi : 3 * c ^ 2 * r ≤ 3 * (1.24245333 : ℝ) ^ 2 * 0.81075 :=
    mul_le_mul (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ hc.le counting_log_bounds.2.le 2) (by norm_num))
      hu hr.le (by norm_num)
  change 0.532674 < 2 / (3 * c ^ 2 * r) ∧ 2 / (3 * c ^ 2 * r) < 0.532687
  rw [lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor
  · linarith only [hhi]
  · linarith only [hlo]

end Brocard.Draft.Kernel
