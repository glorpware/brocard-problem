import Mathlib

/-!
Claim I4.2: multiplying a consecutive pair by small unequal factors cannot give another
consecutive pair.
-/

namespace Brocard.PrimePartition

/-- Keeping the old prime assignments cannot preserve a consecutive split
when the multiplying factors are different and small relative to the old pair. -/
theorem persistent_exclusion {a r s : ℕ} (hr : 0 < r)
    (hneq : r ≠ s) (hsmall : r*s+1 < a) :
    a*r+1 < (a+1)*s ∨ (a+1)*s+1 < a*r := by
  have hsa : s+1 < a := lt_of_le_of_lt
    (by nlinarith [Nat.mul_le_mul_right s hr] : s+1 ≤ r*s+1) hsmall
  rcases lt_or_gt_of_ne hneq with h|h
  · left
    nlinarith [Nat.mul_le_mul_left a (show r+1 ≤ s by omega)]
  · right
    nlinarith [Nat.mul_le_mul_left a (show s+1 ≤ r by omega)]

end Brocard.PrimePartition
