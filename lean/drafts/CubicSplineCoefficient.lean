import drafts.CountingLogBounds

/-!
Claim C10.59. The integer moment triple gives ratio above 0.81073054
and leading coefficient below 0.532687.

Uncompiled draft. Takes the three scaled spline moments as inputs.
Uses the explicit logarithm bounds to prove the strict comparisons.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

/-- S is the mass, b the diagonal, and J an admissible absolute-moment cap. -/
theorem cubic_spline_coefficient {S b J : ℝ}
    (hS : S = 235383653159524) (hb : 3 * b = 3614010834768)
    (hJ : 30 * J = 425470180814341368) :
    0.81073054 < S ^ 2 / (4 * b * J) ∧
      2 / (3 * (Real.log 2 + Real.log 3 / 2) ^ 2 * (S ^ 2 / (4 * b * J))) < 0.532687 := by
  have hr : 0.81073054 < S ^ 2 / (4 * b * J) := by
    rw [hS, show b = 3614010834768 / 3 by linarith only [hb],
      show J = 425470180814341368 / 30 by linarith only [hJ]]
    norm_num
  refine ⟨hr, ?_⟩
  have hsq := pow_le_pow_left₀ (by norm_num) counting_log_bounds.1.le 2
  have hp := mul_le_mul (mul_le_mul_of_nonneg_left hsq (show (0 : ℝ) ≤ 3 by norm_num))
    hr.le (by norm_num) (by positivity)
  have hpos : 0 < 3 * (Real.log 2 + Real.log 3 / 2) ^ 2 * (S ^ 2 / (4 * b * J)) :=
    lt_of_lt_of_le (by norm_num) hp
  rw [div_lt_iff₀ hpos]
  linarith only [hp]

end Brocard.Draft.Kernel
