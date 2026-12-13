import Mathlib.Data.Nat.ModEq

/-!
Claim N4.35. For natural d ≠ 0, a·d and b·d agree modulo 2d exactly
when a and b agree modulo two.
-/

namespace Brocard.CharacterLifting

theorem lift_parity_iff (a b d : ℕ) (hd : d ≠ 0) :
    Nat.ModEq (2 * d) (a * d) (b * d) ↔ Nat.ModEq 2 a b := by
  exact Nat.ModEq.mul_right_cancel_iff' hd

end Brocard.CharacterLifting
