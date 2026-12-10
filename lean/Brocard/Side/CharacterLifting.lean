import Mathlib.Data.Nat.ModEq

/-! Claim N4.35.
# Auxiliary step for power-of-two character lifting (N4.35)

This draft cancels the common power-of-two multiplier before extracting the
next parity equation. It is not a formalization of the full character
hierarchy. The pinned Lean toolchain was unavailable for this run.
-/

namespace Brocard.CharacterLifting

theorem lift_parity_iff (a b d : ℕ) (hd : d ≠ 0) :
    Nat.ModEq (2 * d) (a * d) (b * d) ↔ Nat.ModEq 2 a b := by
  exact Nat.ModEq.mul_right_cancel_iff' hd

end Brocard.CharacterLifting
