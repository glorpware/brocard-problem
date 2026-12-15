import Mathlib

/-!
Claim B8.154. On a finite set of bands the capped coefficients
guarantee their own squared length as a signed signal for every
admissible assignment. The matching fractional assignment gives
the Cauchy bound for every other choice of coefficients.

Uncompiled draft. Here t is the reciprocal of the layer count.
The choice of the cap by continuity and the passage to infinitely
many bands are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem prime_cost_signal {ι : Type*} (s : Finset ι) (w t b x : ι → ℝ)
    {r : ℝ} (hr : 0 ≤ r) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hx : ∀ i ∈ s, 0 ≤ x i) (hb : ∀ i ∈ s, b i = min 1 (r * t i))
    (hcost : (∑ i ∈ s, w i * t i * (2 * x i)) ≤
      ∑ i ∈ s, w i * t i * (1 - b i)) :
    (∑ i ∈ s, w i * b i ^ 2) ≤ ∑ i ∈ s, w i * b i * (1 - 2 * x i) := by
  have hgap := mul_le_mul_of_nonneg_left hcost hr
  rw [mul_sum, mul_sum] at hgap
  have hterm (i : ι) (hi : i ∈ s) :
      w i * b i ^ 2 + r * (w i * t i * (1 - b i)) ≤
      w i * b i * (1 - 2 * x i) + r * (w i * t i * (2 * x i)) := by
    rw [hb i hi]
    rcases le_total 1 (r * t i) with h | h
    · rw [min_eq_left h]
      linarith only [mul_le_mul_of_nonneg_left h (mul_nonneg (hw i hi) (hx i hi))]
    · rw [min_eq_right h]
      exact le_of_eq (by ring)
  have hsum := sum_le_sum hterm
  rw [sum_add_distrib, sum_add_distrib] at hsum
  linarith only [hsum, hgap]

theorem matching_fractions {ι : Type*} (s : Finset ι) (w b c : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * c i * (1 - 2 * ((1 - b i) / 2))) ^ 2 ≤
      (∑ i ∈ s, w i * c i ^ 2) * ∑ i ∈ s, w i * b i ^ 2 := by
  apply sum_sq_le_sum_mul_sum_of_sq_eq_mul
  · exact fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  · exact fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  · intro i _
    ring

end Brocard.Draft.Support
