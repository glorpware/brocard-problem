import Mathlib

/-!
Claim K1.1: if n! + p = m^k with m > 0, then k·log m − log n! lies between p/m^k and p/n!.
-/

namespace Brocard.GammaLog

open Real

/-- Logarithmic residual of a positive real power against the factorial at an integer index. -/
noncomputable def residual (n k : ℕ) (m : ℝ) : ℝ :=
  (k : ℝ) * log m - log (Gamma ((n : ℝ) + 1))

theorem residual_eq_log_ratio (n k : ℕ) {m : ℝ} (hm : 0 < m) :
    residual n k m = log (m ^ k / (n.factorial : ℝ)) := by
  rw [residual, Gamma_nat_eq_factorial, log_div (pow_pos hm k).ne' (by positivity), log_pow]

/-- The signed shift is retained exactly on exponentiating the residual. -/
theorem exp_residual_sub_one (n k : ℕ) {m p : ℝ} (hm : 0 < m)
    (h : (n.factorial : ℝ) + p = m ^ k) :
    exp (residual n k m) - 1 = p / (n.factorial : ℝ) := by
  have hf : (0 : ℝ) < n.factorial := by positivity
  rw [residual_eq_log_ratio n k hm, exp_log (div_pos (pow_pos hm k) hf), ← h]
  field_simp
  ring

/-- Two-sided logarithmic displacement, valid for shifts of either sign if the target is positive. -/
theorem residual_bounds (n k : ℕ) {m p : ℝ} (hm : 0 < m)
    (h : (n.factorial : ℝ) + p = m ^ k) :
    p / m ^ k ≤ residual n k m ∧ residual n k m ≤ p / (n.factorial : ℝ) := by
  have hf : (0 : ℝ) < n.factorial := by positivity
  have hy := pow_pos hm k
  have lo := log_le_sub_one_of_pos (div_pos hf hy)
  have hi := log_le_sub_one_of_pos (div_pos hy hf)
  rw [log_div hf.ne' hy.ne'] at lo
  rw [log_div hy.ne' hf.ne'] at hi
  rw [residual_eq_log_ratio n k hm, log_div hy.ne' hf.ne']
  constructor
  · apply (div_le_iff₀ hy).2
    have hlo := (le_div_iff₀ hy).1 (show log (n.factorial : ℝ) - log (m ^ k) + 1 ≤ (n.factorial : ℝ) / m ^ k by linarith)
    linarith
  · apply (le_div_iff₀ hf).2
    have hhi := (le_div_iff₀ hf).1 (show log (m ^ k) - log (n.factorial : ℝ) + 1 ≤ m ^ k / (n.factorial : ℝ) by linarith)
    linarith

end Brocard.GammaLog
