import Mathlib

/-!
Claim R3.58. For an integer outside {0,1}, the centered square (2u−1)² is at least nine.
-/

namespace Brocard

theorem binary_centered_square_ge_nine {u : ℤ} (h0 : u ≠ 0) (h1 : u ≠ 1) :
    9 ≤ (2 * u - 1)^2 := by
  rcases (show u ≤ -1 ∨ 2 ≤ u by omega) with h | h
  · nlinarith [sq_nonneg (u + 1)]
  · nlinarith [sq_nonneg (u - 2)]

end Brocard
