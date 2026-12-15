import Mathlib

/-!
Claim E3.67 (FS2). At every finite prime the x-coordinate of a point on
y² = x³ − 2m x² + x with x nonzero has even valuation.

Uncompiled draft. The coefficient can be any p-adic integer. Inversion
in x treats a negative valuation with the same argument as a positive one.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

variable {p : ℕ} [hp : Fact p.Prime]

private theorem even_of_positive {x y c : ℚ_[p]} (hx : x ≠ 0)
    (hc : ‖c‖ ≤ 1) (hv : 0 < x.valuation) (he : y ^ 2 = x ^ 3 + c * x ^ 2 + x) :
    Even x.valuation := by
  have hp₁ : 1 < (p : ℝ) := by exact_mod_cast hp.out.one_lt
  have hsmall : ‖x‖ < 1 := by
    rw [Padic.norm_eq_zpow_neg_valuation hx]
    exact zpow_lt_one_of_neg₀ hp₁ (neg_neg_of_pos hv)
  have hc' : ‖x + c‖ ≤ 1 := (Padic.nonarchimedean x c).trans (max_le hsmall.le hc)
  have hunit : ‖x * (x + c) + 1‖ = 1 := by
    have h : ‖x * (x + c) + 1 - 1‖ < ‖(1 : ℚ_[p])‖ := by
      rw [add_sub_cancel_right, norm_one, norm_mul]
      exact (mul_le_of_le_one_right (norm_nonneg x) hc').trans_lt hsmall
    exact (Padic.norm_eq_of_norm_sub_lt_right h).trans (norm_one)
  have hn : ‖y ^ 2‖ = ‖x‖ := by
    rw [he, show x ^ 3 + c * x ^ 2 + x = x * (x * (x + c) + 1) by ring,
      norm_mul, hunit, mul_one]
  have hy : y ^ 2 ≠ 0 := by
    intro hz
    rw [hz, norm_zero] at hn
    exact (norm_pos_iff.mpr hx).ne hn
  rw [Padic.norm_eq_zpow_neg_valuation hy, Padic.norm_eq_zpow_neg_valuation hx,
    zpow_right_inj₀ (by linarith : 0 < (p : ℝ)) hp₁.ne', neg_inj,
    Padic.valuation_pow] at hn
  exact ⟨y.valuation, by norm_num at hn; omega⟩

theorem even_x_of_integral {x y c : ℚ_[p]} (hx : x ≠ 0) (hc : ‖c‖ ≤ 1)
    (he : y ^ 2 = x ^ 3 + c * x ^ 2 + x) : Even x.valuation := by
  rcases lt_trichotomy x.valuation 0 with hn | hz | hp'
  · have hi : 0 < x⁻¹.valuation := by rw [Padic.valuation_inv]; exact neg_pos.mpr hn
    have he' : (y / x ^ 2) ^ 2 = (x⁻¹) ^ 3 + c * (x⁻¹) ^ 2 + x⁻¹ := by
      rw [div_pow, he]
      field_simp
      <;> ring
    have h := even_of_positive (inv_ne_zero hx) hc hi he'
    rw [Padic.valuation_inv] at h
    obtain ⟨z, hz⟩ := h
    exact ⟨-z, by omega⟩
  · rw [hz]
    exact ⟨0, by ring⟩
  · exact even_of_positive hx hc hp' he

/-- The quotient curve C_m in the Selmer calculation. -/
theorem even_x_valuation (m : ℤ) {x y : ℚ_[p]} (hx : x ≠ 0)
    (he : y ^ 2 = x ^ 3 - 2 * (m : ℚ_[p]) * x ^ 2 + x) : Even x.valuation := by
  refine even_x_of_integral (y := y) hx (Padic.norm_int_le_one (-2 * m)) ?_
  push_cast
  rw [he]
  ring

end Brocard.Draft.Frey
