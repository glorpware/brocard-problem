import Mathlib

/-!
Claim A4.73. At the proposed two-assignment threshold, the second
quotient q cannot be positive. In the case S = 1 and q = 0 the
remaining small values of f are also inconsistent.

Uncompiled draft. The three alternatives for q > 0 start after using
the common divisor bounds. P = K³Lq, Q = KL³p. The written proof
establishes the numerical bounds on w, a and R/F and reduces to
these cases.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

theorem small_zero_quotient {f : ℕ} (hl : 2 ≤ f) (hu : f ≤ 7) :
    (2 * f - 1) ^ 19 < (2 * f + 1) ^ 5 * f ^ 19 := by
  interval_cases f <;> norm_num

/-- The product alternative when L ≥ 2 and p q ≠ K⁴ L. -/
private theorem multiply_required {K L p q R : ℝ}
    (hL : 0 < L) (hp : 0 < p) (hq : 0 < q) (hR : 0 < R)
    (h₁ : R * q < 10 / 9 * 1.01 * p ^ 2 * L ^ 4)
    (h₂ : 0.94 * R * p < q ^ 2 * K ^ 4) :
    0.94 * R ^ 2 < 10 / 9 * 1.01 * (K ^ 3 * L * q) * (K * L ^ 3 * p) := by
  refine lt_of_mul_lt_mul_right ?_ (mul_pos hp hq).le
  have hd := mul_lt_mul_of_pos_right h₁ (show 0 < 0.94 * R * p by positivity)
  have he := mul_lt_mul_of_pos_left h₂ (show 0 < 10 / 9 * 1.01 * p ^ 2 * L ^ 4 by
    positivity)
  linarith only [hd, he]

/-- The estimates leave no alternative, including the vanishing second multiple. -/
theorem positive_quotient_impossible {K L p q R F : ℝ}
    (hK : 1 ≤ K) (hL : 0 < L) (hp : 0 < p) (hq : 0 < q) (hF : 0 < F)
    (hr : 13 / 8 * F < R)
    (hP : K ^ 3 * L * q < 1.01 * F) (hQ : 0.94 * (K * L ^ 3 * p) < 1.01 * F)
    (halt :
      R < 1.01 * (K * L ^ 3 * p + K ^ 3 * L * q / 2) ∨
      R * K ^ 3 < 10 / 9 * 1.01 * (K * L ^ 3 * p) ∨
      R * q < 10 / 9 * 1.01 * p ^ 2 * L ^ 4 ∧ 0.94 * R * p < q ^ 2 * K ^ 4) :
    False := by
  have hR : 0 < R := by linarith
  have hk : 0 < K := by linarith
  rcases halt with h | h | ⟨h₁, h₂⟩
  · linarith only [hr, hP, hQ, hF, h]
  · have hh : R ≤ R * K ^ 3 := le_mul_of_one_le_right hR.le (one_le_pow₀ hK)
    linarith only [hr, hQ, hF, h, hh]
  · have h := multiply_required hL hp hq hR h₁ h₂
    have h₃ := mul_lt_mul_of_pos_right hP (show 0 < K * L ^ 3 * p by positivity)
    have h₄ := mul_lt_mul_of_pos_left hQ hF
    have h₅ := mul_lt_mul_of_pos_right hr hR
    have h₆ := mul_lt_mul_of_pos_left hr hF
    linarith only [h, h₃, h₄, h₅, h₆, sq_nonneg F]

end Brocard.Draft.UnitHeight.Exchange
