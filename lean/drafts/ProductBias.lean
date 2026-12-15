import Mathlib

/-!
Claim I4.26. The product of the moduli squared of the biased
two-point transforms is bounded by an exponential in the sum
of the squared principal angles.

Uncompiled draft. This is the finite estimate at any bias in [0,1].
The lower bounds on the angles and the limiting distribution are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.ProductSums

open Finset Real

/-- The complex number 1-β + β exp(iθ) in real coordinates. -/
noncomputable def factor (β θ : ℝ) : ℂ :=
  ⟨1 - β + β * cos θ, β * sin θ⟩

private theorem factor_sq (β θ : ℝ) :
    ‖factor β θ‖ ^ 2 = 1 - 2 * β * (1 - β) * (1 - cos θ) := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [factor]
  linarith only [congrArg (fun t => β ^ 2 * t) (sin_sq_add_cos_sq θ)]

private theorem factor_exp {β θ : ℝ} (hb : 0 ≤ β) (hb' : β ≤ 1) (hθ : |θ| ≤ π) :
    ‖factor β θ‖ ^ 2 ≤ exp ((-4 * β * (1 - β) / π ^ 2) * θ ^ 2) := by
  rw [factor_sq]
  have h := mul_le_mul_of_nonneg_left (cos_le_one_sub_mul_cos_sq hθ)
    (show 0 ≤ β * (1 - β) from mul_nonneg hb (sub_nonneg.mpr hb'))
  calc
    _ ≤ (-4 * β * (1 - β) / π ^ 2) * θ ^ 2 + 1 := by
      simp only [div_eq_mul_inv] at h ⊢
      linarith only [h]
    _ ≤ _ := add_one_le_exp _

theorem biased_decay {ι : Type*} (S : Finset ι) (θ : ι → ℝ) {β : ℝ}
    (hb : 0 ≤ β) (hb' : β ≤ 1) (hθ : ∀ i ∈ S, |θ i| ≤ π) :
    (∏ i ∈ S, ‖factor β (θ i)‖ ^ 2) ≤
      exp ((-4 * β * (1 - β) / π ^ 2) * ∑ i ∈ S, θ i ^ 2) := by
  rw [mul_sum, Real.exp_sum]
  exact prod_le_prod (fun _ _ => sq_nonneg _) (fun i hi => factor_exp hb hb' (hθ i hi))

end Brocard.Draft.ProductSums
