import Mathlib

/-!
Claim K2.1: for n ≥ 1, each value between n! and (n+1)! is taken by Gamma exactly once on
[n+1, n+2].
-/

namespace Brocard.GammaLog

open Real

/-- Every real target between adjacent factorials has a unique interpolating
Gamma argument between their arguments.  The lower bound on n avoids the initial turn of Gamma. -/
theorem gamma_cell_existsUnique {n : ℕ} (hn : 1 ≤ n) {Y : ℝ}
    (hlo : (n.factorial : ℝ) ≤ Y) (hhi : Y ≤ ((n + 1).factorial : ℝ)) :
    ∃! x : ℝ, x ∈ Set.Icc ((n : ℝ) + 1) ((n : ℝ) + 1 + 1) ∧ Gamma x = Y := by
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hc : ContinuousOn Gamma (Set.Icc ((n : ℝ) + 1) ((n : ℝ) + 1 + 1)) := by
    intro x hx
    apply ContinuousAt.continuousWithinAt
    apply DifferentiableAt.continuousAt (𝕜 := ℝ)
    apply differentiableAt_Gamma
    intro j
    have hj : (0 : ℝ) ≤ j := Nat.cast_nonneg j
    linarith [hx.1]
  have hnext : Gamma ((n : ℝ) + 1 + 1) = ((n + 1).factorial : ℝ) := by
    simpa only [Nat.cast_add_one] using Gamma_nat_eq_factorial (n+1)
  have hy : Y ∈ Set.Icc (Gamma ((n : ℝ) + 1)) (Gamma ((n : ℝ) + 1 + 1)) := by
    rw [Gamma_nat_eq_factorial, hnext]
    exact ⟨hlo, hhi⟩
  obtain ⟨x, hx, heq⟩ := intermediate_value_Icc (by linarith) hc hy
  refine ⟨x, ⟨hx, heq⟩, ?_⟩
  intro z hz
  apply Gamma_strictMonoOn_Ici.injOn _ _ (hz.2.trans heq.symm)
  · exact (show (2 : ℝ) ≤ z by linarith [hz.1.1])
  · exact (show (2 : ℝ) ≤ x by linarith [hx.1])

end Brocard.GammaLog
