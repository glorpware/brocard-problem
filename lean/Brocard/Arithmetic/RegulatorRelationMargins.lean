import Mathlib.Tactic

/-!
Claim A9.37. Rational scalar margins for the five-point and three-point
regulator packing inequalities. The analytic inequalities are assumptions.
This draft is not a formalization of abc or of the ideal packing theorem.
-/

namespace Brocard.Packing

/-- Two relaxed normalized packing inequalities conflict with their caps. -/
theorem regulator_relation_margins (d r m : ℚ)
    (hd : 6931 / 10000 ≤ d) :
    (r ≤ 10001 / 10000 → m ≤ 122 / 1000 →
      5*d ≤ 2*r+12*m → False) ∧
    (r ≤ 5001 / 10000 → m ≤ 269 / 1000 →
      3*d ≤ 2*r+4*m → False) := by
  constructor <;> intro hr hm hp <;> linarith

end Brocard.Packing
