import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Linarith
import Brocard.Distances.DifferenceIdentity

/-!
Claim M4.18: a positive common shift with exponent gap at least the first
exponent forces the larger unshifted number above the square of the smaller.
This applies without a bound on the base or its prime support.
-/

namespace Brocard.CommonBase

/-- Positivity of the common shift makes the power multiplier strictly smaller
than the multiplier between the original numbers. -/
theorem positive_shift_multiplier_power_lt {F R p b i d : ℕ} (_hF : 0 < F)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    b ^ d < R := by
  have hpow : 2 ≤ b ^ d := le_trans hb (Nat.le_pow (by omega))
  rw [pow_add, ← h₁] at h₂
  by_contra! hle
  have hmul := Nat.mul_le_mul_left F hle
  nlinarith

/-- The two strict integer inequalities leave the smaller number strictly
below the original multiplier minus one when the exponent gap is large. -/
theorem positive_shift_exponent_multiplier_bound {F R p b i d : ℕ} (hF : 0 < F)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d) (hid : i ≤ d)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    F < R - 1 := by
  have hlt := positive_shift_multiplier_power_lt hF hp hb hd h₁ h₂
  have hpow := Nat.pow_le_pow_right (by omega : 0 < b) hid
  omega

/-- If the exponent gap is at least the first exponent, the unshifted larger
number exceeds the square of the unshifted smaller number. -/
theorem positive_shift_exponent_barrier {F R p b i d : ℕ} (hF : 0 < F)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d) (hid : i ≤ d)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    F ^ 2 < F * R := by
  have hlt := positive_shift_multiplier_power_lt hF hp hb hd h₁ h₂
  have hpow := Nat.pow_le_pow_right (by omega : 0 < b) hid
  have hFR : F < R := by omega
  nlinarith

/-- Factorial specialization, in particular covering every pair whose first
exponent is one. -/
theorem factorial_exponent_gap_barrier {n t p b i d : ℕ}
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d) (hid : i ≤ d)
    (h₁ : n.factorial + p = b ^ i)
    (h₂ : (n + t).factorial + p = b ^ (i + d)) :
    n.factorial ^ 2 < (n + t).factorial := by
  rw [← Nat.factorial_mul_ascFactorial] at h₂ ⊢
  exact positive_shift_exponent_barrier (Nat.factorial_pos n) hp hb hd hid h₁ h₂

end Brocard.CommonBase
