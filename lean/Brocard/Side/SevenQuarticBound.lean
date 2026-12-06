import Mathlib
import Brocard.Side.EvenBracket

/-!
Claim N1.2: every fourth power is at least 944 away from 7!.
-/

namespace Brocard.QuarticMinimum

/-- The exact lower bound at the seventh factorial. -/
theorem factorial_seven_bound (m : ℤ) : 944 ≤ |(Nat.factorial 7 : ℤ)-m^4| := by
  have h := even_bracket (F := (Nat.factorial 7:ℤ)) (k:=4) (z:=8) (by decide)
    (by decide) m
  norm_num [Nat.factorial] at h ⊢
  exact h

end Brocard.QuarticMinimum
