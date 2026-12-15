import Mathlib

/-!
Claim B8.133. A move in the prescribed standardized interval puts
the log ratio strictly between h and 2h. The actual gap is then
larger than one once D h is at least one.

Uncompiled draft. The existence and number of admissible moves are
the analytic inputs. The sign ε records the direction of the transfer.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Real

theorem center_move {Z S ε μ σ h : ℝ} (he : ε ^ 2 = 1) (hs : 0 < σ)
    (hit : |(S - μ) / σ - ε * (3 * h / 2 - (Z + ε * μ)) / σ| < h / (2 * σ)) :
    h < Z + ε * S ∧ Z + ε * S < 2 * h := by
  have ha : |ε| = 1 := by
    rcases sq_eq_one_iff.mp he with h₁ | h₁ <;> rw [h₁] <;> norm_num
  rw [← sub_div, abs_div, abs_of_pos hs, show h / (2 * σ) = h / 2 / σ by field_simp <;> ring] at hit
  have ht := (div_lt_div_iff_of_pos_right hs).mp hit
  have hv : |Z + ε * S - 3 * h / 2| < h / 2 := by
    calc
      _ = |ε * ((S - μ) - ε * (3 * h / 2 - (Z + ε * μ)))| := by
        congr 1
        linarith only [congrArg (fun t => t * (3 * h / 2 - Z - ε * μ)) he]
      _ = |(S - μ) - ε * (3 * h / 2 - (Z + ε * μ))| := by rw [abs_mul, ha, one_mul]
      _ < _ := ht
  rw [abs_lt] at hv
  constructor <;> linarith only [hv.1, hv.2]

theorem gap_from_log {D E h : ℝ} (hd : 0 < D) (he : 0 < E)
    (hh : 1 ≤ D * h) (hr : h < log (E / D)) : 1 < E - D := by
  have h₁ := hr.trans_le (Real.log_le_sub_one_of_pos (div_pos he hd))
  have h₂ : D * h < D * (E / D - 1) := mul_lt_mul_of_pos_left h₁ hd
  rw [mul_sub, mul_div_cancel₀ _ hd.ne', mul_one] at h₂
  exact hh.trans_lt h₂

end Brocard.Draft.Support
