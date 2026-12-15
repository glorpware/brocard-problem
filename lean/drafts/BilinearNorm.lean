import Mathlib

/-!
Claim E3.111. Two complex sequences each of squared norm at
most K have weighted product sum of absolute value at most WK
when the weights have absolute value at most W.

Uncompiled draft. These are the two rows of character sums after
separating the coefficients. They need not be conjugates.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Finset

theorem bilinear_norm {ι : Type*} (S : Finset ι) (a b w : ι → ℂ)
    {K W : ℝ} (hW : 0 ≤ W) (hw : ∀ i ∈ S, ‖w i‖ ≤ W)
    (ha : ∑ i ∈ S, ‖a i‖ ^ 2 ≤ K) (hb : ∑ i ∈ S, ‖b i‖ ^ 2 ≤ K) :
    ‖∑ i ∈ S, w i * (a i * b i)‖ ≤ W * K := by
  have aux : ∑ i ∈ S, ‖a i‖ * ‖b i‖ ≤ K := by
    have h : ∑ i ∈ S, 2 * (‖a i‖ * ‖b i‖) ≤ ∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2) :=
      sum_le_sum fun i _ => by linarith only [sq_nonneg (‖a i‖ - ‖b i‖)]
    rw [← mul_sum, sum_add_distrib] at h
    linarith only [h, ha, hb]
  refine (norm_sum_le _ _).trans (le_trans ?_ (mul_le_mul_of_nonneg_left aux hW))
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [norm_mul, norm_mul]
  exact mul_le_mul_of_nonneg_right (hw i hi) (mul_nonneg (norm_nonneg _) (norm_nonneg _))

end Brocard.Draft.QuadraticSieve
