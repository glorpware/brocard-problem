import Mathlib

/-!
Claim M1.3: |7! − m³| = 127 exactly when m = 17.
-/

namespace Brocard.CubeMinimum

/-- The unique integer attaining that bound is seventeen. -/
theorem factorial_seven_equality (m : ℤ) :
    |(Nat.factorial 7 : ℤ) - m ^ 3| = 127 ↔ m = 17 := by
  constructor
  · intro h
    norm_num [Nat.factorial] at h
    have ho : Odd (3 : ℕ) := ⟨1, rfl⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hm | hm
    · have hc := ho.pow_le_pow.mpr (show m ≤ 16 by omega)
      have hdist := le_abs_self (5040 - m ^ 3)
      norm_num at hc
      omega
    · have hc := ho.pow_le_pow.mpr (show 18 ≤ m by omega)
      have hdist := neg_le_abs (5040 - m ^ 3)
      norm_num at hc
      omega
  · rintro rfl
    norm_num [Nat.factorial]

end Brocard.CubeMinimum
