import Mathlib

/-! DRAFT, not compiled in this research environment.
These scalar identities support the weighted-box and five-function
evaluation budgets; they do not formalize the analytic counting theorem. -/

namespace Brocard.PadeWeightedBudgetDraft

theorem box_height_margin (d : ℤ) :
    2 * (2*d+5) - 3*d = d+10 := by
  ring

theorem box_power_margin (d : ℤ) :
    2*d*(2*d+5) + 5*d*(d+1) - (3*d)*(3*d-1) = 18*d := by
  ring

theorem first_evaluation_margin (N L : ℝ) (hL : N ≤ L) :
    (7/6 : ℝ) * ((4/5 : ℝ)*L) + N/50 - L ≤ -7*N/150 := by
  linarith

theorem second_evaluation_margin (N L : ℝ) (hL : N ≤ L) :
    L + N/100 - (4/3 : ℝ)*((4/5 : ℝ)*L) + N/50 ≤ -11*N/300 := by
  linarith

end Brocard.PadeWeightedBudgetDraft
