import Mathlib

/-!
Claim E3.151. Restore two tail masses after arbitrary deletions
and bound the original bias on the intervening band. The deletion
budget applies to both sides together.

Uncompiled draft. The inputs include a lower estimate for the sum
of the two original masses at the two cutoffs.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

theorem restored_bias {px qx py qy p q B D H : ℝ}
    (hp : p ≤ B) (hq : q ≤ B) (hdel : px - p + (qy - q) ≤ D)
    (hall : H ≤ (px + qx) + (py + qy)) :
    H - 2 * D - 4 * B ≤ |(py - px) - (qy - qx)| := by
  apply le_trans _ (le_abs_self _)
  linarith only [hp, hq, hdel, hall]

end Brocard.Draft.CrossResidue
