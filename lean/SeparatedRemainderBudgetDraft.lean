import Mathlib

/-!
Scalar remainder budget for D3.34. Uncompiled draft only:
the coefficient estimates, analytic remainder, and integer
denominator divisibility are not formalized here.
-/

namespace Brocard.Approximation

theorem separatedRemainderBudget (a d F err : ℚ)
    (ha : 0 < a) (hcap : a * d ≤ 6 * F)
    (herr : 6 * F * |err| < a) : d * |err| < 1 := by
  by_contra! h
  have h₁ : a ≤ a * (d * |err|) := by
    simpa only [mul_one] using mul_le_mul_of_nonneg_left h ha.le
  have h₂ : (a * d) * |err| ≤ (6 * F) * |err| :=
    mul_le_mul_of_nonneg_right hcap (abs_nonneg err)
  nlinarith [h₁, h₂, herr]

end Brocard.Approximation
