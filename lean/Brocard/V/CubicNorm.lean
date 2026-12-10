import Mathlib

/-!
Claim V4.10. Exact norm identity for a signed sum of cubes.
For differences substitute -v for v.
-/

namespace Brocard.Carries

theorem cubic_norm (u v : ℤ) :
    4 * (u ^ 2 - u * v + v ^ 2) = (u + v) ^ 2 + 3 * (u - v) ^ 2 := by
  ring

end Brocard.Carries
