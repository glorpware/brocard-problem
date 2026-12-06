import Mathlib

/-!
Claim K2.2: the position of an inverse-Gamma root inside its cell lies between two log quotients.
-/

namespace Brocard.GammaLog

open Real

private theorem logGamma_recurrence {y : ℝ} (hy : 0 < y) :
    (log ∘ Gamma) (y + 1) = (log ∘ Gamma) y + log y := by
  simp only [Function.comp_apply, Gamma_add_one hy.ne',
    log_mul hy.ne' (Gamma_pos_of_pos hy).ne', add_comm]

/-- Exact Gamma secant comparison on the entire cell to the right of an integer index. -/
theorem logGamma_cell_bounds {n : ℕ} (hn : 1 ≤ n) {u : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1) :
    u * log (n : ℝ) ≤ log (Gamma ((n : ℝ) + 1 + u)) - log (n.factorial : ℝ) ∧
    log (Gamma ((n : ℝ) + 1 + u)) - log (n.factorial : ℝ) ≤ u * log ((n : ℝ) + 1) := by
  rcases hu.eq_or_lt with rfl | hpos
  · simp [Gamma_nat_eq_factorial]
  have lo := BohrMollerup.f_add_nat_ge convexOn_log_Gamma (@logGamma_recurrence)
      (n := n+1) (by omega) hpos
  have hi := BohrMollerup.f_add_nat_le convexOn_log_Gamma (@logGamma_recurrence)
      (n := n+1) (by omega) hpos hu'
  simp only [Function.comp_apply, Nat.cast_add_one, Gamma_nat_eq_factorial,
    add_sub_cancel_right] at lo hi
  constructor <;> linarith

/-- Once a real inverse Gamma root has been localized to one cell, its distance
from the integer endpoint is enclosed by two explicit quotients. -/
theorem gamma_inverse_cell_bounds {n : ℕ} (hn : 2 ≤ n) {u Y : ℝ} (hu : 0 ≤ u)
    (hu' : u ≤ 1) (hY : Gamma ((n : ℝ) + 1 + u) = Y) :
    (log Y - log (n.factorial : ℝ)) / log ((n : ℝ) + 1) ≤ u ∧
    u ≤ (log Y - log (n.factorial : ℝ)) / log (n : ℝ) := by
  have hOne : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  have h := logGamma_cell_bounds (n := n) (by omega) hu hu'
  rw [hY] at h
  exact ⟨(div_le_iff₀ (log_pos (by linarith))).2 h.2, (le_div_iff₀ (log_pos hOne)).2 h.1⟩

end Brocard.GammaLog
