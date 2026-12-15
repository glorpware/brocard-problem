import Mathlib

/-!
Claim B8.155. If the test coefficients times the exponents
are capped by r, a bound on the sum of the prime logarithms
limits the loss in signed projection. Fixed common layers
can then be included before normalizing the test.

Uncompiled draft. No asymptotic prime estimates are used here.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem capped_layer_cost {ι : Type*} (s : Finset ι) (w k : ι → ℝ)
    {r F : ℝ} (hr : 0 ≤ r) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hk : ∀ i ∈ s, 0 < k i) (hf : (∑ i ∈ s, w i) ≤ F) :
    (∑ i ∈ s, k i * min 1 (r / k i) * w i) ≤ r * F := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hf hr)
  rw [mul_sum]
  refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_right ?_ (hw i hi)
  calc
    _ ≤ k i * (r / k i) :=
      mul_le_mul_of_nonneg_left (min_le_right _ _) (hk i hi).le
    _ = r := mul_div_cancel₀ r (hk i hi).ne'

theorem extra_layer_projection {P V D A : ℝ} (hpos : 0 < V + D)
    (ha : A ≤ 2 * P - V) : A + D ≤ (P + D) ^ 2 / (V + D) := by
  apply (le_div_iff₀ hpos).mpr
  linarith only [mul_le_mul_of_nonneg_right ha hpos.le, sq_nonneg (P - V)]

end Brocard.Draft.Support
