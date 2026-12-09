import Mathlib.Tactic

/-!
Claim A9.23. Scalar contradiction used by the degree-six radical-saving argument.
The analytic bounds are hypotheses. This draft does not assert the abc conjecture
or prove the analytic argument.
-/

namespace Brocard.Packing

/-- Relaxed lower and upper bounds from the degree-six argument conflict. -/
theorem mixed_degree_six_margin {n L : ℚ} (hn : 0 < n)
    (hl : 17 / 100 * n ≤ L)
    (hu : 2997 / 1000 * L ≤ 101 / 200 * n) : False := by
  linarith

end Brocard.Packing
