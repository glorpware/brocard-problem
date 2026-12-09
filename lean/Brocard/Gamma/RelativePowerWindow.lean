import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Claim K4.8: exact reduction of relative proximity to a fixed-base power to a
closed logarithmic interval. This is an algebraic helper, not a formalization
of the exponential-sum or distribution arguments in K4.1--K4.7 and K4.9.

Plain statement: for real F > 0, b > 1, 0 ≤ d < 1 and a natural number j,
|b^j - F| ≤ d * F holds exactly when
(log F + log (1 - d)) / log b ≤ j ≤ (log F + log (1 + d)) / log b.
-/

namespace Brocard.FactorialPhase

/-- For a positive reference value and tolerance below one, proximity to a
nonnegative integral power is exactly membership of its exponent in the
corresponding closed interval. Specialize `F` to the real coercion of `n!`. -/
theorem relative_power_window_iff {F b d : ℝ} (hF : 0 < F) (hb : 1 < b)
    (hd : 0 ≤ d) (hd1 : d < 1) (j : ℕ) :
    |b ^ j - F| ≤ d * F ↔
      (Real.log F + Real.log (1 - d)) / Real.log b ≤ (j : ℝ) ∧
      (j : ℝ) ≤ (Real.log F + Real.log (1 + d)) / Real.log b := by
  have hb0 : 0 < b := lt_trans zero_lt_one hb
  have hpow : 0 < b ^ j := pow_pos hb0 j
  have hminus : 0 < 1 - d := sub_pos.mpr hd1
  have hplus : 0 < 1 + d := by linarith
  have hlow : 0 < (1 - d) * F := mul_pos hminus hF
  have hhigh : 0 < (1 + d) * F := mul_pos hplus hF
  have hlog : 0 < Real.log b := Real.log_pos hb
  rw [abs_le]
  constructor
  · rintro ⟨hl, hu⟩
    constructor
    · apply (div_le_iff₀ hlog).2
      have hv : (1 - d) * F ≤ b ^ j := by nlinarith
      have hz := Real.log_le_log hlow hv
      rw [Real.log_mul hminus.ne' hF.ne', Real.log_pow] at hz
      linarith
    · apply (le_div_iff₀ hlog).2
      have hv : b ^ j ≤ (1 + d) * F := by nlinarith
      have hz := Real.log_le_log hpow hv
      rw [Real.log_pow, Real.log_mul hplus.ne' hF.ne'] at hz
      linarith
  · rintro ⟨hl, hu⟩
    have hll := (div_le_iff₀ hlog).1 hl
    have hul := (le_div_iff₀ hlog).1 hu
    have hzl : Real.log ((1 - d) * F) ≤ Real.log (b ^ j) := by
      rw [Real.log_mul hminus.ne' hF.ne', Real.log_pow]
      linarith
    have hzu : Real.log (b ^ j) ≤ Real.log ((1 + d) * F) := by
      rw [Real.log_pow, Real.log_mul hplus.ne' hF.ne']
      linarith
    have hvl := (Real.log_le_log_iff hlow hpow).1 hzl
    have hvu := (Real.log_le_log_iff hpow hhigh).1 hzu
    constructor <;> nlinarith

end Brocard.FactorialPhase
