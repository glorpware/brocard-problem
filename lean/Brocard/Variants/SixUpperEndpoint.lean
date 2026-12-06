import Mathlib

/-!
Claim H1.15: 6! + 5·6² = 30² and 180 is not a square.
-/

namespace Brocard.SharpBoundary

/-- The upper nonsquare endpoint occurs at 6!. -/
theorem six_upper : (6 : ℕ).factorial + 5*6^2 = 30^2 ∧
    (∀ t : ℕ, t^2 ≠ 180) := by
  refine ⟨by decide, ?_⟩
  intro t h
  by_cases ht : t ≤ 13
  · have hh := Nat.pow_le_pow_left ht 2
    omega
  · have hh := Nat.pow_le_pow_left (by omega : 14 ≤ t) 2
    omega

end Brocard.SharpBoundary
