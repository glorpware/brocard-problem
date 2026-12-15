import Mathlib

/-!
Claim B8.117. The next digit measures the ratio of the parts of V
assigned to consecutive factors. At index j the retained denominator
also bounds a period of length at most 2j+2.

Uncompiled draft. The sign of the logged ratio uses the chosen
orientation. The period length is supplied by the word argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Real GenContFract

/-- The digit is A = 2m and V = qz. The two logarithms correspond
to which of the two neighbors receives q. -/
theorem digit_ratio {m q z d : ℝ} (hm : 1 ≤ m) (hz : 0 < z)
    (hd : 0 ≤ d) (hd' : d ≤ z) (hq : q = m * z + d) :
    q * z / z ^ 2 ≤ 2 * m ∧ 2 * m ≤ 2 * (q * z / z ^ 2) ∧
      log (q / z) = log (2 * m / 2 + d / z) ∧
      log (z / q) = -log (2 * m / 2 + d / z) := by
  have h₁ : q * z / z ^ 2 = q / z := by field_simp <;> ring
  have h₂ : q / z = 2 * m / 2 + d / z := by rw [hq]; field_simp <;> ring
  have h₃ : 0 ≤ d / z := div_nonneg hd hz.le
  have h₄ : d / z ≤ 1 := (div_le_one hz).mpr hd'
  rw [h₁, show z / q = (q / z)⁻¹ by rw [inv_div], log_inv, h₂]
  exact ⟨by linarith, by linarith, rfl, rfl⟩

private theorem golden_fib (j : ℕ) :
    goldenRatio ^ j ≤ goldenRatio * (Nat.fib (j + 1) : ℝ) := by
  induction j using Nat.twoStepInduction with
  | zero => simpa using one_lt_goldenRatio.le
  | one => simp
  | more j ih ih' =>
    have he := goldenRatio_pow_sub_goldenRatio_pow j
    rw [Nat.fib_add_two (n := j + 1)]
    push_cast
    linarith only [he, ih, ih']

/-- Use an actual denominator of Mathlib's continued fraction. -/
theorem period_bound {R : ℝ} {j s : ℕ}
    (hlive : j = 0 ∨ ¬ (GenContFract.of R).TerminatedAt (j - 1))
    (hs : s ≤ 2 * j + 2) :
    (s : ℝ) ≤ 4 + 2 * log ((GenContFract.of R).dens j) / log goldenRatio := by
  have hb := succ_nth_fib_le_of_nth_den hlive
  have h₁ := (golden_fib j).trans (mul_le_mul_of_nonneg_left hb goldenRatio_pos.le)
  have h₂ := Real.log_le_log (pow_pos goldenRatio_pos j) h₁
  have hz : 0 < (GenContFract.of R).dens j :=
    pos_of_mul_pos_right ((pow_pos goldenRatio_pos j).trans_le h₁) goldenRatio_pos.le
  rw [log_pow, log_mul goldenRatio_pos.ne' hz.ne'] at h₂
  have h₃ : (s : ℝ) ≤ 2 * j + 2 := by exact_mod_cast hs
  have hp := log_pos one_lt_goldenRatio
  rw [← sub_le_iff_le_add', le_div_iff₀ hp]
  linarith only [h₂, mul_le_mul_of_nonneg_right h₃ hp.le]

end Brocard.Draft.Support
