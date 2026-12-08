import Mathlib

/-!
Claim A6.36: scalar margin for the adaptive effective Pell-index restriction.
The factorial, valuation-mass and Pell-index inequalities are hypotheses.
Draft only: pinned Lean build and axiom audit not performed.
-/

namespace Brocard.PellIndex

theorem adaptive_pell_index_margin {n t F W A L : ℝ} {k : ℕ}
    (hn : 0 < n) (ht : 7440 ≤ t)
    (hF : F ≤ n * (t - 99 / 100))
    (hW : n * (t / 3 - 1) ≤ W)
    (hL : 2 * L ≤ n / 100)
    (hA : 0 ≤ A) (hcap : (k : ℝ) * A ≤ F)
    (h3 : k = 3 → W + 69 / 100 * n ≤ A)
    (h4 : 4 ≤ k → W - 2 * L ≤ A) : k ≤ 2 := by
  by_contra! h
  have hk : k = 3 ∨ 4 ≤ k := by omega
  rcases hk with hk | hk
  · subst k
    have hh := h3 rfl
    norm_num at hcap
    nlinarith only [hn, hF, hW, hcap, hh]
  · have hk' : (4 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    have hc := mul_le_mul_of_nonneg_right hk' hA
    have hm : t / 4 < t / 3 - 101 / 100 := by linarith
    have hp := mul_lt_mul_of_pos_left hm hn
    have hh := h4 hk
    nlinarith only [hn, hF, hW, hL, hcap, hc, hp, hh]

end Brocard.PellIndex
