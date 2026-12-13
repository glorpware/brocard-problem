import Mathlib

/-!
Claim A10.86. The norms (c ± 1)² − (c² − 1) equal ±2(c ± 1), with
matching signs. The identities hold for every integer c.
-/

namespace Brocard.ShiftNeighborNorm

theorem neighbor_norm (c : ℤ) :
    (c - 1)^2 - (c^2 - 1) = -2 * (c - 1) ∧
    (c + 1)^2 - (c^2 - 1) = 2 * (c + 1) := by
  constructor <;> ring

end Brocard.ShiftNeighborNorm
