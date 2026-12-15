import Mathlib

/-!
Claim A4.69. The initial logarithmic means have a drop bounded below
in terms of log X and log R, with a total loss of at most 54/R.

Uncompiled draft. The inputs are the two additive estimates obtained
by taking logarithms of the products. Here r = log R, ξ = log X,
t = log(KL/R), and δ will be R⁻¹.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

noncomputable def rate : ℝ := (5 + Real.sqrt 21) / 2

theorem rate_eq : rate ^ 2 = 5 * rate - 1 := by
  unfold rate
  nlinarith only [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 21)]

theorem rate_bounds : 19 / 4 < rate ∧ rate < 5 := by
  unfold rate
  constructor <;> nlinarith only [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 21),
    Real.sqrt_nonneg (21 : ℝ)]

/-- The mean inequality with separate losses 14δ and 8δ in the input. -/
theorem first_drop {r ξ t m γ s δ : ℝ} (hm : 0 ≤ m) (hγ : 0 ≤ γ) (hd : 0 ≤ δ)
    (hr : |r - 2 * ξ - 5 * t + m - 5 * γ| ≤ 14 * δ)
    (hs : |s - t + m / 2 + 2 * γ| ≤ 8 * δ) :
    (rate - 3) / 5 * (rate * ξ - r) + 3 / 2 * m + 13 * γ - 54 * δ ≤
      (r + t) / 2 - rate * s := by
  obtain ⟨hl, hu⟩ := rate_bounds
  have he : (r + t) / 2 - rate * s =
      (rate - 3) / 5 * (rate * ξ - r) + (3 * rate + 1) / 10 * m +
      (3 * rate - 1 / 2) * γ +
      (rate - 1 / 2) / 5 * (r - 2 * ξ - 5 * t + m - 5 * γ) -
      rate * (s - t + m / 2 + 2 * γ) := by
    have h : (5 * rate - 1 - rate ^ 2) * ξ = 0 := by rw [rate_eq]; ring
    nlinarith only [h]
  have h₁ := mul_le_mul_of_nonneg_left (abs_le.mp hr).1
    (by linarith : 0 ≤ (rate - 1 / 2) / 5)
  have h₂ := mul_le_mul_of_nonneg_left (abs_le.mp hs).2 (by linarith : 0 ≤ rate)
  have h₃ := mul_le_mul_of_nonneg_right
    (by linarith : 3 / 2 ≤ (3 * rate + 1) / 10) hm
  have h₄ := mul_le_mul_of_nonneg_right
    (by linarith : 13 ≤ 3 * rate - 1 / 2) hγ
  have h₅ := mul_le_mul_of_nonneg_right
    (by linarith : (rate - 1 / 2) / 5 * 14 + rate * 8 ≤ 54) hd
  rw [he]
  linarith only [h₁, h₂, h₃, h₄, h₅]

end Brocard.Draft.UnitHeight.Exchange
