import Mathlib

/-!
Claim K1.2: positive integers whose logarithms differ by less than log((A+1)/A) are equal.
-/

namespace Brocard.GammaLog

open Real

/-- The nearest other logarithm to log A is log(A+1). Thus this strict symmetric
radius is optimal for a certificate based only on integrality. -/
theorem integer_log_isolation {A B : ℤ} (hA : 0 < A) (hB : 0 < B) :
    |log (B : ℝ) - log (A : ℝ)| < log (((A : ℝ) + 1) / A) ↔ B = A := by
  have ha : (0 : ℝ) < A := by exact_mod_cast hA
  have hb : (0 : ℝ) < B := by exact_mod_cast hB
  have hs : (0 : ℝ) < (A : ℝ) + 1 := by positivity
  constructor
  · intro h
    obtain ⟨hlo,hhi⟩ := abs_lt.mp h
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hg : (B : ℝ) + 1 ≤ A := by exact_mod_cast (show B + 1 ≤ A by omega)
      have hd : log ((A : ℝ) / B) < log (((A : ℝ)+1)/A) := by
        rw [log_div ha.ne' hb.ne']
        linarith
      have hr := (Real.log_lt_log_iff (div_pos ha hb) (div_pos hs ha)).mp hd
      have hp := (div_lt_div_iff₀ hb ha).mp hr
      have hmul := mul_le_mul_of_nonneg_left (show (B : ℝ) ≤ A-1 by linarith) hs.le
      nlinarith
    · have hg : (A : ℝ) + 1 ≤ B := by exact_mod_cast (show A + 1 ≤ B by omega)
      rw [log_div hs.ne' ha.ne'] at hhi
      have hd : log (B : ℝ) < log ((A : ℝ) + 1) := by linarith
      exact (not_lt_of_ge hg) ((Real.log_lt_log_iff hb hs).mp hd)
  · rintro rfl
    rw [sub_self, abs_zero]
    apply log_pos
    exact (one_lt_div ha).2 (by linarith)

/-- The adjacent integer A+1 attains the exclusion radius exactly. -/
theorem next_integer_attains_radius {A : ℤ} (hA : 0 < A) :
    |log ((A : ℝ) + 1) - log (A : ℝ)| = log (((A : ℝ) + 1) / A) := by
  have ha : (0 : ℝ) < A := by exact_mod_cast hA
  rw [log_div (by positivity) ha.ne', abs_of_nonneg]
  exact sub_nonneg.mpr (log_le_log ha (by linarith))

end Brocard.GammaLog
