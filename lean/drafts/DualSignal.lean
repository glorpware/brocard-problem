import Mathlib

/-!
Claim B8.156. A test cap gives a lower bound for the
optimal squared signal. At the optimal coefficients the
inequality is an equality if the count budget is saturated.

Uncompiled draft. The proof treats any finite list. The text
handles convergence in the application to all exponent bands.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem dual_signal {ι : Type*} (s : Finset ι) (w b c : ι → ℝ) {R θ : ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hcost : (∑ i ∈ s, w i * c i * (1 - b i)) ≤ 2 * R * θ) :
    (∑ i ∈ s, w i * (2 * c i - c i ^ 2)) - 4 * R * θ ≤
      ∑ i ∈ s, w i * b i ^ 2 := by
  have hterm (i : ι) (hi : i ∈ s) :
      w i * (2 * c i - c i ^ 2) ≤
        w i * b i ^ 2 + 2 * (w i * c i * (1 - b i)) := by
    linarith only [mul_nonneg (hw i hi) (sq_nonneg (c i - b i))]
  have h := sum_le_sum hterm
  rw [sum_add_distrib, ← mul_sum] at h
  linarith only [h, hcost]

theorem dual_signal_eq {ι : Type*} (s : Finset ι) (w b : ι → ℝ) {r θ : ℝ}
    (hcost : (∑ i ∈ s, w i * b i * (1 - b i)) = 2 * r * θ) :
    (∑ i ∈ s, w i * (2 * b i - b i ^ 2)) - 4 * r * θ =
      ∑ i ∈ s, w i * b i ^ 2 := by
  rw [show 4 * r * θ = 2 * (2 * r * θ) by ring, ← hcost,
    mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun i _ => by ring

end Brocard.Draft.Support
