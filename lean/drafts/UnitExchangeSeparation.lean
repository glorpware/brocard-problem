import drafts.UnitExchangeGrowth

/-!
Claim A4.72. For the growing coefficients, the smaller lower bound
19/4 for the preceding means still suffices to rule out simultaneous
vanishing by separation of rational logarithms.

Uncompiled draft of the final separation argument, conditional on the
size estimates and the improved bound on the two logarithmic errors.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

private theorem sharp_errors {s : ℝ} (hs : 19 / 4 < s) :
    3 * exp (-4 * s) < exp (-(15 * s / 4)) ∧
      8 * exp (-17 * s / 4) < exp (-(15 * s / 4)) := by
  have h : 3 < exp (s / 4) := by
    have h₁ : 27 / 10 < exp 1 := by linarith [exp_one_gt_d9]
    have h₂ : 19 / 16 < exp (s / 4 - 1) := by linarith [add_one_le_exp (s / 4 - 1)]
    calc
      3 < exp (s / 4 - 1) * exp 1 := by
        nlinarith only [h₁, h₂, mul_pos (sub_pos.mpr h₁) (sub_pos.mpr h₂)]
      _ = exp (s / 4) := by rw [← exp_add, sub_add_cancel]
  constructor
  · calc
      _ < exp (s / 4) * exp (-4 * s) :=
        mul_lt_mul_of_pos_right h (exp_pos _)
      _ = _ := by rw [← exp_add]; ring_nf
  · have hg : 8 < exp (s / 4) * exp (s / 4) := by nlinarith
    calc
      _ < exp (s / 4) * exp (s / 4) * exp (-17 * s / 4) :=
        mul_lt_mul_of_pos_right hg (exp_pos _)
      _ = _ := by rw [← exp_add, ← exp_add]; ring_nf

/-- The assumed bounds are needed only at j < i, including when i = 1. -/
theorem sharp_separation (Z s : ℕ → ℝ) {i : ℕ} (hi : 1 ≤ i) (h₁ : Z 1 ≠ 0)
    (h₀ : |4 * Z 0 / 3 - Z 1| ≤ exp (-4 * s 1))
    (hs : ∀ j, 1 ≤ j → j < i → 19 / 4 < s j)
    (hr : ∀ j, 1 ≤ j → j < i → ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      (a : ℝ) ≤ exp (15 * s j / 4) ∧ (b : ℝ) ≤ exp (15 * s j / 4) ∧
      Z j = log a - log b)
    (he : ∀ j, 1 ≤ j → j < i →
      |Z (j + 1) - 3 * Z j + Z (j - 1)| ≤ 8 * exp (-17 * s j / 4)) :
    Z i ≠ 0 := by
  exact no_zero_of_separation (c := 8) Z s hi h₁ h₀
    (fun j hj hj' => sharp_errors (hs j hj hj')) hr he

end Brocard.Draft.UnitHeight.Exchange
