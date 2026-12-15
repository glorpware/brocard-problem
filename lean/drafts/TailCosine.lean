import Mathlib

/-!
Claim I4.34. At frequencies where every remaining phase has
magnitude at most one half, the fair tail transform is bounded
by a Gaussian with the actual sum of squared weights.

Uncompiled draft. The tail variance estimate and the bounds at
larger frequencies are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset Real

private theorem small_cos {x : ℝ} (hx : |x| ≤ 1 / 2) :
    |cos x| ≤ exp ((-2 / π ^ 2) * x ^ 2) := by
  have hs := pow_le_pow_left₀ (abs_nonneg _) hx 2
  rw [sq_abs] at hs
  have h : 0 ≤ cos x := by
    linarith only [hs, (show 1 - x ^ 2 / 2 ≤ cos x from one_sub_sq_div_two_le_cos)]
  rw [abs_of_nonneg h]
  have hc := cos_le_one_sub_mul_cos_sq (hx.trans (by linarith only [pi_gt_three] : 1 / 2 ≤ π))
  refine le_trans ?_ (add_one_le_exp _)
  simp only [div_eq_mul_inv] at hc ⊢
  linarith only [hc]

theorem fair_decay {ι : Type*} (a : Finset ι) (b : ι → ℝ) {s : ℝ}
    (hs : ∀ i ∈ a, |s * b i| ≤ 1 / 2) :
    |∏ i ∈ a, cos (s * b i)| ≤ exp ((-2 / π ^ 2) * s ^ 2 * ∑ i ∈ a, b i ^ 2) := by
  rw [abs_prod, mul_sum, exp_sum]
  refine prod_le_prod (fun _ _ => abs_nonneg _) ?_
  intro i hi
  rw [mul_assoc (-2 / π ^ 2), ← mul_pow]
  exact small_cos (hs i hi)

end Brocard.Draft.Split
