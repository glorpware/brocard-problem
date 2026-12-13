import Brocard.Analytic.ShiftedDyadicSum

/-!
Claim C8.3. The 4 log N estimate holds on the closed integer windows.
Evaluating the dyadic sums gives an explicit cubic in J = floor(log₂ X)
for real X ≥ 64. The starting corrections are 91 and 21.
-/

namespace Brocard.Analytic

open Finset Asymptotics Filter

/-- Subtract the first six terms in the sums of squares and first powers. -/
theorem dyadic_moments (J : ℕ) (hJ : 6 ≤ J) :
    (∑ k ∈ Ico 7 (J + 2), (k : ℝ) ^ 2) =
      ((J : ℝ) + 1) * (J + 2) * (2 * J + 3) / 6 - 91 ∧
    (∑ k ∈ Ico 7 (J + 2), (k : ℝ)) = ((J : ℝ) + 1) * (J + 2) / 2 - 21 := by
  induction J, hJ using Nat.le_induction with
  | base => norm_num [show Ico 7 (6 + 2) = ({7} : Finset ℕ) by decide]
  | succ k hk ih =>
    rw [show k + 1 + 2 = k + 2 + 1 by omega, sum_Ico_succ_top (by omega : 7 ≤ k + 2),
      sum_Ico_succ_top (by omega : 7 ≤ k + 2), ih.1, ih.2]
    push_cast
    constructor <;> ring

/-- Unoptimized polynomial with a parameter for the local constant. -/
noncomputable def dyadicPolynomial (c : ℝ) (J : ℕ) : ℝ :=
  63 + 10 * c * Real.log 2 ^ 2 * (((J : ℝ) + 1) * (J + 2) * (2 * J + 3) / 6 - 91) +
    c * Real.log 2 * (((J : ℝ) + 1) * (J + 2) / 2 - 21)

theorem brown_dyadic_polynomial :
    (∀ N H : ℕ, 64 ≤ N → (H : ℝ) ≤ N / (10 * Real.log (2 * N)) →
      ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N) ∧
    (∀ X : ℝ, 64 ≤ X →
      let J := ⌊Real.logb 2 X⌋₊
      brownCount X ≤ dyadicPolynomial 4 J ∧ brownCount X ≤ dyadicPolynomial 2 J) ∧
    (∀ X : ℝ, 1 ≤ X → brownCount X ≤ 80000 * (1 + Real.log X) ^ 3) ∧
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  refine ⟨local_global_brown_count.1, ?_, local_global_brown_count.2⟩
  intro X hx J
  obtain ⟨h₂, h₁⟩ := dyadic_moments J (real_dyadic_cutoff hx).1
  unfold dyadicPolynomial
  rw [← h₂, ← h₁, show (10 : ℝ) * 4 = 40 by norm_num, show (10 : ℝ) * 2 = 20 by norm_num]
  exact ⟨shifted_dyadic_sum.2.1 X hx, shifted_dyadic_sum_strong hx⟩

end Brocard.Analytic
