import Brocard.Analytic.ExplicitDyadicSum

/-!
Claim C6.3. Every admissible closed window contains at most 4 log N
Brown indices. With t = floor(log₂ X) ≥ 6, the integer block partition
gives 63 + 40 (log 2)² ∑ k² + 4 log 2 ∑ k through X. Each sum runs from
7 through t+1 inclusive. This is a cubic logarithmic count.
-/

namespace Brocard.Analytic

open Finset Asymptotics Filter

/-- The change of variable k = j+1 preserves the last possibly truncated slab. -/
theorem shifted_sum_identity (a b : ℝ) (t : ℕ) :
    63 + (∑ j ∈ Ico 6 (t + 1), (a * slabLog j ^ 2 + b * slabLog j)) =
      63 + a * Real.log 2 ^ 2 * (∑ k ∈ Ico 7 (t + 2), (k : ℝ) ^ 2) +
        b * Real.log 2 * ∑ k ∈ Ico 7 (t + 2), (k : ℝ) := by
  rw [← sum_Ico_add' (fun k : ℕ => (k : ℝ) ^ 2) 6 (t + 1) 1,
    ← sum_Ico_add' (fun k : ℕ => (k : ℝ)) 6 (t + 1) 1,
    add_assoc, mul_sum, mul_sum, ← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro j _
  unfold slabLog
  push_cast
  ring

theorem shifted_dyadic_sum :
    (∀ N H : ℕ, 64 ≤ N → (H : ℝ) ≤ N / (10 * Real.log (2 * N)) →
      ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N) ∧
    (∀ X : ℝ, 64 ≤ X →
      let t := ⌊Real.logb 2 X⌋₊
      brownCount X ≤ 63 + 40 * Real.log 2 ^ 2 * (∑ k ∈ Ico 7 (t + 2), (k : ℝ) ^ 2) +
        4 * Real.log 2 * ∑ k ∈ Ico 7 (t + 2), (k : ℝ)) ∧
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  refine ⟨local_global_brown_count.1, ?_, brown_count_isBigO⟩
  intro X hx t
  rw [← shifted_sum_identity]
  exact explicit_dyadic_sum.1 X hx

/-- Equation (14) of the packing review uses the tighter estimate in each block. -/
theorem shifted_dyadic_sum_strong {X : ℝ} (hX : 64 ≤ X) :
    let t := ⌊Real.logb 2 X⌋₊
    brownCount X ≤ 63 + 20 * Real.log 2 ^ 2 * (∑ k ∈ Ico 7 (t + 2), (k : ℝ) ^ 2) +
      2 * Real.log 2 * ∑ k ∈ Ico 7 (t + 2), (k : ℝ) := by
  intro t
  rw [← shifted_sum_identity]
  exact sharp_dyadic_sum hX

end Brocard.Analytic
