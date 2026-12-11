import Mathlib

/-!
Claim T6.8: auxiliary positive-depth transfer.

Draft, not built in the authoring environment. This scalar lemma is only
the multiplication step in T6.2, not a formalization of Yu's theorem or
the complete smooth-neighbour argument. No new axioms are introduced.
-/

namespace Brocard

theorem movingPrimeDepthTransfer (N p d B : ℝ) (hp : 0 < p)
    (hdepth : N ≤ 2 * p * d) (hbound : d < B) : N < 2 * p * B := by
  exact lt_of_le_of_lt hdepth (mul_lt_mul_of_pos_left hbound (by positivity))

end Brocard
