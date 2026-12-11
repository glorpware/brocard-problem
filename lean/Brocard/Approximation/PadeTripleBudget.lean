import Mathlib

/-!
Claim D3.39. Auxiliary scalar budget for the explicit Padé triple cutoff.

Uncompiled draft: the pinned Lean 4.24.0 toolchain is unavailable in this
environment. This statement contains none of the analytic Padé argument.
-/

namespace Brocard.PadeTriple

theorem scalar_budget (n d b : ℚ)
    (hd_lower : (342 : ℚ) * n / 1000 ≤ d)
    (hd_upper : d ≤ (343 : ℚ) * n / 1000)
    (hb : b ≤ n / 10000) :
    (29 : ℚ) / 20 * d + b - (499 : ℚ) / 1000 * n ≤
        -(31 : ℚ) * n / 20000 ∧
    (501 : ℚ) / 1000 * n - ((35 : ℚ) / 12 - (29 : ℚ) / 20) * d ≤
        -(3 : ℚ) * n / 5000 := by
  constructor <;> linarith

end Brocard.PadeTriple
