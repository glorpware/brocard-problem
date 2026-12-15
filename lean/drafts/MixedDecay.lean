import drafts.PhaseGap

/-!
Claims I4.32, I4.35 and I4.39. Each prime contributes a two-point
factor. Squaring the norm expresses its loss as the variance of its bit
times the squared chord. These losses add in the exponential bound,
even when the probabilities differ at every prime.

Uncompiled draft. Separation of character values is a separate input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset

theorem chord_loss (b : ℝ) {z : ℂ} (hz : ‖z‖ = 1) :
    ‖1 - (b : ℂ) + b * z‖ ^ 2 = 1 - b * (1 - b) * ‖1 - z‖ ^ 2 := by
  rw [chord_sq hz, Complex.sq_norm, Complex.normSq_apply]
  have h : z.re * z.re + z.im * z.im = 1 := by
    rw [← Complex.normSq_apply, ← Complex.sq_norm, hz, one_pow]
  simp only [Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im,
    Complex.one_re, Complex.one_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.re_ofReal_mul, Complex.im_ofReal_mul]
  linarith only [congrArg (fun x => b ^ 2 * x) h]

theorem mixed_decay {ι : Type*} (s : Finset ι) (b : ι → ℝ) (z : ι → ℂ)
    (hz : ∀ i ∈ s, ‖z i‖ = 1) :
    ‖∏ i ∈ s, (1 - (b i : ℂ) + b i * z i)‖ ^ 2 ≤
      Real.exp (-(∑ i ∈ s, b i * (1 - b i) * ‖1 - z i‖ ^ 2)) := by
  rw [norm_prod, ← prod_pow, ← sum_neg_distrib, Real.exp_sum]
  refine prod_le_prod (fun _ _ => sq_nonneg _) ?_
  intro i hi
  rw [chord_loss _ (hz i hi), sub_eq_neg_add]
  exact Real.add_one_le_exp _

end Brocard.Draft.Split
