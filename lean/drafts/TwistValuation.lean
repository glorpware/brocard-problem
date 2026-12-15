import Mathlib

/-!
Claim E3.93. On the quotient curve for a quadratic twist, the
x-coordinate of a generic local point has even valuation at every
prime away from the twisting factor.

Uncompiled draft. Only the valuation step is proved here. The
local duality statement and the square tests for units are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

variable {p : ℕ} [hp : Fact p.Prime]

private theorem small_unit_factor {x y a c b : ℚ_[p]} (hx : x ≠ 0)
    (ha : ‖a‖ ≤ 1) (hc : ‖c‖ ≤ 1) (hb : ‖b‖ = 1) (hv : 0 < x.valuation)
    (he : y ^ 2 = a * x ^ 3 + c * x ^ 2 + b * x) : Even x.valuation := by
  have hp₁ : 1 < (p : ℝ) := by exact_mod_cast hp.out.one_lt
  have hs : ‖x‖ < 1 := by
    rw [Padic.norm_eq_zpow_neg_valuation hx]
    exact zpow_lt_one_of_neg₀ hp₁ (neg_neg_of_pos hv)
  have hax : ‖a * x‖ ≤ 1 := by
    rw [norm_mul]
    exact (mul_le_of_le_one_right (norm_nonneg a) hs.le).trans ha
  have hu : ‖a * x + c‖ ≤ 1 := (Padic.nonarchimedean _ _).trans (max_le hax hc)
  have hunit : ‖x * (a * x + c) + b‖ = 1 := by
    have h : ‖x * (a * x + c) + b - b‖ < ‖b‖ := by
      rw [add_sub_cancel_right, hb, norm_mul]
      exact (mul_le_of_le_one_right (norm_nonneg x) hu).trans_lt hs
    exact (Padic.norm_eq_of_norm_sub_lt_right h).trans hb
  have hn : ‖y ^ 2‖ = ‖x‖ := by
    rw [he, show a * x ^ 3 + c * x ^ 2 + b * x = x * (x * (a * x + c) + b) by ring,
      norm_mul, hunit, mul_one]
  have hy : y ^ 2 ≠ 0 := by
    intro hz
    rw [hz, norm_zero] at hn
    exact (norm_pos_iff.mpr hx).ne hn
  rw [Padic.norm_eq_zpow_neg_valuation hy, Padic.norm_eq_zpow_neg_valuation hx,
    zpow_right_inj₀ (by linarith : 0 < (p : ℝ)) hp₁.ne', neg_inj,
    Padic.valuation_pow] at hn
  exact ⟨y.valuation, by norm_num at hn; omega⟩

/-- The unit D is the local twisting parameter. Take c = -2Dm. -/
theorem even_twist_valuation {x y D c : ℚ_[p]} (hx : x ≠ 0) (hD : ‖D‖ = 1)
    (hc : ‖c‖ ≤ 1) (he : y ^ 2 = x ^ 3 + c * x ^ 2 + D ^ 2 * x) :
    Even x.valuation := by
  have hu : ‖D ^ 2‖ = 1 := by rw [norm_pow, hD, one_pow]
  have h1 : ‖(1 : ℚ_[p])‖ = 1 := norm_one
  rcases lt_trichotomy x.valuation 0 with hn | hz | hv
  · have hi : 0 < x⁻¹.valuation := by rw [Padic.valuation_inv]; exact neg_pos.mpr hn
    have he' : (y / x ^ 2) ^ 2 = D ^ 2 * x⁻¹ ^ 3 + c * x⁻¹ ^ 2 + 1 * x⁻¹ := by
      rw [div_pow, he]
      field_simp
      <;> ring
    have h := small_unit_factor (inv_ne_zero hx) hu.le hc h1 hi he'
    rw [Padic.valuation_inv] at h
    obtain ⟨k, hk⟩ := h
    exact ⟨-k, by omega⟩
  · rw [hz]
    exact ⟨0, by ring⟩
  · exact small_unit_factor (y := y) hx h1.le hc hu hv (by rw [one_mul]; exact he)

end Brocard.Draft.Frey
