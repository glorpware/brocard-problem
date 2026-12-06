import Mathlib

/-!
Claim M1.4: a constant C with C·n < |n! − m³| for all n ≥ 7 is below 127/7.
-/

namespace Brocard.CubeMinimum

/-- The seven-factorial witness caps every strict universal linear estimate. -/
theorem strict_linear_slope_lt (C : ℚ)
    (h : ∀ (n : ℕ) (m : ℤ), 7 ≤ n →
      C * n < ((|(Nat.factorial n : ℤ) - m ^ 3| : ℤ) : ℚ)) : C < 127 / 7 := by
  have h7 := h 7 17 (by decide)
  norm_num [Nat.factorial] at h7
  linarith

end Brocard.CubeMinimum
