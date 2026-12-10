import Mathlib

/-! DRAFT, not compiled in this research environment.
Auxiliary scalar budgets only, not a formalization of Padé or counting. -/
namespace Brocard.PadeNearMaximalBudgetDraft

theorem height_margin :
    (29 : ℚ)/10000 + 1/400 + 1001/8000 < 7/50 := by norm_num

theorem prefactor_margin :
    (1 : ℚ) + 7/50 + 251/1000 + 251/400000 + 1/800 < 7/5 := by norm_num

theorem tail_margin :
    (35 : ℚ)/12 * (287/288) > 29/10 := by norm_num

theorem first_exponent :
    (7 : ℚ)/5 * (17/50) + 1/1000 - 499/1000 = -11/500 := by norm_num

theorem second_exponent :
    (501 : ℚ)/1000 - (29/10 - 7/5) * (339/1000) = -3/400 := by norm_num

end Brocard.PadeNearMaximalBudgetDraft
