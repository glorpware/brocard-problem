import Mathlib
import Brocard.Distances.CubeBracket

/-!
Claim M1.2: every integer cube is at least 127 away from 7!.
-/

namespace Brocard.CubeMinimum

/-- At index seven every integer cube is at distance at least 127. -/
theorem factorial_seven_bound (m : ℤ) : 127 ≤ |(Nat.factorial 7 : ℤ) - m ^ 3| := by
  have h := bracket_bound (F := (Nat.factorial 7 : ℤ)) (z := 17) m
  norm_num [Nat.factorial] at h ⊢
  exact h

end Brocard.CubeMinimum
