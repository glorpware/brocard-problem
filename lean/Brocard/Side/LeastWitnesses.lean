import Mathlib

/-!
Claim N2.10: both least shared shifts are attained.
-/

namespace Brocard.RatioGap

/-- Both boundary shifts are attained. -/
theorem least_witnesses :
    (Nat.factorial 8:ℤ)-10044=174^2 ∧ (Nat.factorial 9:ℤ)-10044=594^2 ∧
    (Nat.factorial 8:ℤ)+11664=228^2 ∧ (Nat.factorial 9:ℤ)+11664=612^2 := by
  norm_num [Nat.factorial]

end Brocard.RatioGap
