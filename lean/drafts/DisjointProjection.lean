import Mathlib

/-!
Claim B8.150. Use a common coefficient for each disjoint part
to convert several signed inequalities into one lower bound
on a projection. The loss is weighted by absolute coefficients.

Uncompiled draft. The exponent and progression weight estimates
and the signed kernel count are separate inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem disjoint_projection {ι : Type*} (s : Finset ι)
    (b d m err : ι → ℝ) (h : ℝ)
    (hp : ∀ i ∈ s, 0 < b i → b i * d i * h - err i ≤ m i)
    (hn : ∀ i ∈ s, b i < 0 → m i ≤ b i * d i * h + err i) :
    (∑ i ∈ s, b i ^ 2 * d i) * h - (∑ i ∈ s, |b i| * err i) ≤
      ∑ i ∈ s, b i * m i := by
  rw [sum_mul, ← sum_sub_distrib]
  apply sum_le_sum
  intro i hi
  rcases lt_trichotomy (b i) 0 with hb | hb | hb
  · rw [abs_of_neg hb]
    linarith only [mul_le_mul_of_nonpos_left (hn i hi hb) hb.le]
  · simp [hb]
  · rw [abs_of_pos hb]
    linarith only [mul_le_mul_of_nonneg_left (hp i hi hb) hb.le]

/-- Squared projection after normalization, keeping two independent errors. -/
theorem normalized_projection {p N S E F : ℝ} (hn : 0 < N)
    (hl : 0 ≤ S - E) (hp : S - E ≤ p) (hu : N ≤ S + F) :
    (S - E) ^ 2 / (S + F) ≤ p ^ 2 / N := by
  have hsq := pow_le_pow_left₀ hl hp 2
  exact div_le_div₀ (sq_nonneg p) hsq hn hu

end Brocard.Draft.Support
