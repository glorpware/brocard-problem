import Mathlib.Tactic

/-! Draft auxiliary source for A6.42.

Plain statement: if a = 1 modulo 3 and y is not divisible by 3, then
3 + 12*a*y^2 is 6 modulo 9.  With D = 3*a, this is the cubic
multiplier 3 + 4*D*y^2 in the ramified Pell argument.  It has exactly
one factor of three.  This lemma does not formalize class numbers,
the fundamental-unit argument, or the complete factorial exclusion.

Verification state: DRAFT / NOT BUILT.  The pinned Lean 4.24.0 and Lake
executables were unavailable in this research environment.  No claim
is promoted to `formalized` on the strength of this source.  It is a
standalone file, outside Brocard.lean and the project-wide axiom audit.

Reproduce after installing the pinned project toolchain and Mathlib:
  cd lean
  lake env lean PellPlateauRamified.lean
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
