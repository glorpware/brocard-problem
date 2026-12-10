import Mathlib

/-! Claim A10.86: elementary norm identities for A10.74. The class-field argument
is not formalized here. This source is an unbuilt draft. -/

namespace Brocard.ShiftNeighborNorm

theorem neighbor_norm (c : ℤ) :
    (c - 1)^2 - (c^2 - 1) = -2 * (c - 1) ∧
    (c + 1)^2 - (c^2 - 1) = 2 * (c + 1) := by
  constructor <;> ring

end Brocard.ShiftNeighborNorm
