import Mathlib.Tactic

/-!
Claim A9.23. For rational n > 0, the inequalities 17n/100 ≤ L and
2997L/1000 ≤ 101n/200 are incompatible. This is the numerical step only.
-/

namespace Brocard.Packing

/-- Relaxed lower and upper bounds from the degree-six argument conflict. -/
theorem mixed_degree_six_margin {n L : ℚ} (hn : 0 < n)
    (hl : 17 / 100 * n ≤ L)
    (hu : 2997 / 1000 * L ≤ 101 / 200 * n) : False := by
  linarith

end Brocard.Packing
