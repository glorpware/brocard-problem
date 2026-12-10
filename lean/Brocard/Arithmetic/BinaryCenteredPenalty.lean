import Mathlib

/-! Claim R3.58: elementary centered square penalty for a nonbinary integer.
Unbuilt draft; not a formalization of the CRT ellipsoid or abc. -/

namespace Brocard

theorem binary_centered_square_ge_nine {u : ℤ} (h0 : u ≠ 0) (h1 : u ≠ 1) :
    9 ≤ (2 * u - 1)^2 := by
  rcases (show u ≤ -1 ∨ 2 ≤ u by omega) with h | h
  · nlinarith [sq_nonneg (u + 1)]
  · nlinarith [sq_nonneg (u - 2)]

end Brocard
