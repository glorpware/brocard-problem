import Mathlib

/-!
Claim N1.3: |7! − m⁴| = 944 exactly when m = ±8.
-/

namespace Brocard.QuarticMinimum

/-- Exactly the signed bases of absolute value eight attain the quartic gap. -/
theorem factorial_seven_equality (m : ℤ) :
    |(Nat.factorial 7:ℤ)-m^4|=944 ↔ m=8 ∨ m= -8 := by
  constructor
  · intro h
    norm_num [Nat.factorial] at h
    have hlow := le_abs_self (5040-m^4)
    have hhigh := neg_le_abs (5040-m^4)
    by_cases h8 : |m|=8
    · rcases le_or_gt 0 m with hm | hm
      · left; rwa [abs_of_nonneg hm] at h8
      · right; rwa [abs_of_neg hm, neg_eq_iff_eq_neg] at h8
    have he : Even (4:ℕ) := by decide
    rcases lt_or_gt_of_ne h8 with hlt | hgt
    · have hc := pow_le_pow_left₀ (abs_nonneg m) (show |m| ≤ 7 by omega) 4
      rw [he.pow_abs] at hc
      norm_num at hc
      omega
    · have hc := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 9) (show 9 ≤ |m| by omega) 4
      rw [he.pow_abs] at hc
      norm_num at hc
      omega
  · rintro (rfl|rfl) <;> norm_num [Nat.factorial]

end Brocard.QuarticMinimum
