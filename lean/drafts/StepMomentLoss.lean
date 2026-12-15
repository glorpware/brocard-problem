import Mathlib

/-!
Claim C10.55. A step profile with norm one loses at most h²/3
from the discrete objective in passing to the continuum ratio.

Uncompiled draft. Uses the mass and tent moment bound for the step profile.
Approximation by continuous ramps stays in the manuscript.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

/-- Here A sums the positive-direction correlations and W sums their
absolute values times the lag. The manuscript uses this in the nonzero-mass case. -/
theorem step_moment_loss {h A W S J : ℝ} (hJ : 0 < J)
    (hs : S = h * (1 + 2 * A)) (hj : J ≤ h ^ 2 * (1 / 3 + 2 * W)) :
    h * (1 + 2 * (A - h * W)) - h ^ 2 / 3 ≤ S ^ 2 / (4 * J) := by
  calc
    _ = h * (1 + 2 * A) - h ^ 2 * (1 / 3 + 2 * W) := by ring
    _ ≤ S - J := sub_le_sub hs.ge hj
    _ ≤ _ := by
      rw [le_div_iff₀ (by positivity)]
      nlinarith only [sq_nonneg (S - 2 * J)]

end Brocard.Draft.Kernel
