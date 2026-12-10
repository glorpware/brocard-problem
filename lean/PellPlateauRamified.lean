import Mathlib.Tactic

/-!
A6.42 auxiliary congruence. If a is 1 modulo 3 and y is prime to 3, then 3 + 12*a*y^2 is 6 modulo 9. The ramified Pell argument uses its exact valuation at 3. Run `lake env lean PellPlateauRamified.lean` in the pinned project.
-/

namespace Brocard.PellPlateau

/-- The ramified cubic multiplier is divisible by three but not by nine. -/
theorem ramified_cubic_factor_mod_nine (a y : Nat)
    (ha : a % 3 = 1) (hy : y % 3 ≠ 0) :
    (3 + 12 * a * y ^ 2) % 9 = 6 := by
  have hy_lt : y % 3 < 3 := Nat.mod_lt y (by decide)
  have hy_cases : y % 3 = 1 ∨ y % 3 = 2 := by omega
  have hproduct : (a * y ^ 2) % 3 = 1 := by
    rcases hy_cases with h1 | h2
    · simp [Nat.mul_mod, Nat.pow_mod, ha, h1]
    · simp [Nat.mul_mod, Nat.pow_mod, ha, h2]
  have hexpand : 3 + 12 * a * y ^ 2 = 3 + 12 * (a * y ^ 2) := by ring
  rw [hexpand]
  omega

end Brocard.PellPlateau

#print axioms Brocard.PellPlateau.ramified_cubic_factor_mod_nine
