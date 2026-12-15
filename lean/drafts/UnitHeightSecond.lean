import Mathlib

/-!
Claim A4.58, negative case. For R > 2 the cubic bound on S = KL
and the two bounds from the first quotient j imply K S < f + 1.
Thus h j − K S cannot be a negative multiple of f if h j ≥ 1.

Uncompiled draft. The small R cases and the zero case are separate.
The variables in the size argument are real, with denominators cleared.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

theorem second_bound {K S R f : ℝ} (hK : 0 < K) (hS : 0 < S)
    (hR : 2 < R) (hf : 0 < f)
    (hc : f ^ 2 * S ^ 3 < (f ^ 2 + K) * R ^ 3)
    (hj : K * f * R < f ^ 2 + K) (ht : 3 * K * R < 4 * f) :
    K * S < f + 1 := by
  have hr : 0 < R := by linarith
  have h₁ : 3 * f ^ 2 * (S - R) < K * R := by
    apply lt_of_mul_lt_mul_right _ (sq_nonneg R)
    nlinarith only [hc, show 0 ≤ f ^ 2 * (S - R) ^ 2 * (S + 2 * R) by positivity]
  have h₂ : 3 * K < 2 * f := by
    nlinarith only [ht, mul_lt_mul_of_pos_left hR hK]
  have h₃ : 3 * f ^ 2 * (K * S - f) < K ^ 2 * R + 3 * K * f := by
    nlinarith only [mul_lt_mul_of_pos_left h₁ hK, mul_lt_mul_of_pos_left hj hf]
  have h₄ : K ^ 2 * R + 3 * K * f < 3 * f ^ 2 := by
    nlinarith only [mul_lt_mul_of_pos_right ht hK, mul_lt_mul_of_pos_right h₂ hf,
      sq_pos_of_pos hf]
  have h₅ : K * S - f < 1 := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ 3 * f ^ 2 by positivity)
    simpa only [mul_one] using h₃.trans h₄
  linarith only [h₅]

theorem second_nonneg {K S f h j q : ℤ} (hf : 0 < f) (hhj : 1 ≤ h * j)
    (hb : K * S < f + 1) (hq : f * q = h * j - K * S) :
    0 ≤ q := by
  by_contra! h
  have hq' : q ≤ -1 := by omega
  nlinarith only [mul_le_mul_of_nonneg_left hq' hf.le, hhj, hb, hq]

end Brocard.Draft.UnitHeight
