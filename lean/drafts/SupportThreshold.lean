import Mathlib

/-!
Claim B8.119 and Claim B8.125. The constant term in the logarithmic threshold
has the sign of the difference between the critical count constant
and the proposed count constant.

Uncompiled draft. The scalar identity uses t = k + 1 and a positive
loss factor D, respectively four and two. The analytic passage to a limiting margin is separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Real

theorem threshold_margin {t D b ρ c : ℝ} (κ : ℝ)
    (ht : 0 < t) (hD : 0 < D) (hb : 0 < b) (hρ : 0 < ρ) (hc : 0 < c) :
    let C := ρ / (D * b) * exp ((κ + 1 / (2 * t)) / ρ)
    let δ := t * (κ - ρ * log (D * b * c / ρ)) + 1 / 2
    δ = t * ρ * log (C / c) ∧ (0 < δ ↔ c < C) ∧ (δ < 0 ↔ C < c) := by
  intro C δ
  have hC : 0 < C := by unfold C; positivity
  have he : δ = t * ρ * log (C / c) := by
    have hr : C / c = exp ((κ + 1 / (2 * t)) / ρ) / (D * b * c / ρ) := by
      unfold C
      field_simp <;> ring
    rw [hr, log_div (exp_pos _).ne' (by positivity), log_exp]
    unfold δ
    field_simp
    <;> ring
  refine ⟨he, ?_, ?_⟩
  · rw [he, mul_pos_iff_of_pos_left (mul_pos ht hρ),
      log_div hC.ne' hc.ne', sub_pos, log_lt_log_iff hc hC]
  · rw [he, ← mul_zero (t * ρ), mul_lt_mul_iff_right₀ (mul_pos ht hρ),
      log_div hC.ne' hc.ne', sub_neg, log_lt_log_iff hC hc]

end Brocard.Draft.Support
