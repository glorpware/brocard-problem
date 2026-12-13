import Brocard.Analytic.ExplicitDyadicSum

/-!
Claim C9.3. In addition to the 4 log N estimate on closed windows, the
number through real X ≥ 64 is at most 63 + 28 log 2 times the sum of
(j+1)² for 6 ≤ j ≤ floor(log₂ X). The stronger local bound even allows 16.
-/

namespace Brocard.Analytic

open Finset Filter Asymptotics

/-- After removing log 2 and the quadratic factor, the coefficient is
at most 20 log 2 + 2, which is less than 16. -/
theorem slab_coefficient (j : ℕ) :
    20 * slabLog j ^ 2 + 2 * slabLog j ≤
      16 * Real.log 2 * ((j : ℝ) + 1) ^ 2 := by
  let r := (j : ℝ) + 1
  have hr : 1 ≤ r := by unfold r; simp
  have ha : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
  have he : 20 * Real.log 2 * r + 2 ≤ 16 * r := by
    have := mul_le_mul_of_nonneg_right
      (show Real.log 2 ≤ 7 / 10 by linarith [Real.log_two_lt_d9]) (show 0 ≤ r by linarith)
    linarith
  have hh := mul_le_mul_of_nonneg_left he (show 0 ≤ r * Real.log 2 by positivity)
  change 20 * (r * Real.log 2) ^ 2 + 2 * (r * Real.log 2) ≤ 16 * Real.log 2 * r ^ 2
  linarith only [hh]

theorem quadratic_slab_count :
    (∀ N H : ℕ, 64 ≤ N → (H : ℝ) ≤ N / (10 * Real.log (2 * N)) →
      ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N) ∧
    (∀ X : ℝ, 64 ≤ X →
      let S := ∑ j ∈ Ico 6 (⌊Real.logb 2 X⌋₊ + 1), ((j : ℝ) + 1) ^ 2
      brownCount X ≤ 63 + 16 * Real.log 2 * S ∧ brownCount X ≤ 63 + 28 * Real.log 2 * S) ∧
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  refine ⟨local_global_brown_count.1, ?_, brown_count_isBigO⟩
  intro X hx S
  have h : brownCount X ≤ 63 + 16 * Real.log 2 * S := by
    apply (sharp_dyadic_sum hx).trans
    unfold S
    rw [mul_sum]
    exact add_le_add_left (sum_le_sum (fun j _ => slab_coefficient j)) 63
  have hs : 0 ≤ S := sum_nonneg (fun _ _ => sq_nonneg _)
  exact ⟨h, h.trans (by gcongr; norm_num)⟩

end Brocard.Analytic
