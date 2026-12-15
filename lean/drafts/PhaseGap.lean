import Mathlib

/-!
Claim I4.30. A deficit in a weighted sum of unit complex numbers
forces a lower bound for the sum of squared distances to one after
any common rotation, allowing the maximum weight as a factor.

Uncompiled draft. The deficit estimate for primes needs the
explicit formula under Dirichlet GRH in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset

theorem chord_sq {z : ℂ} (hz : ‖z‖ = 1) :
    ‖1 - z‖ ^ 2 = 2 * (1 - z.re) := by
  have h := congrArg (fun r : ℝ => r ^ 2) hz
  change ‖z‖ ^ 2 = 1 ^ 2 at h
  rw [Complex.sq_norm, Complex.normSq_apply] at h ⊢
  simp only [Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im]
  linarith only [h]

theorem deficit_chords {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ)
    {C δ : ℝ} (hw : ∀ i ∈ s, w i ≤ C) (hz : ∀ i ∈ s, ‖z i‖ = 1)
    (hd : ‖∑ i ∈ s, (w i : ℂ) * z i‖ ≤ (∑ i ∈ s, w i) - δ)
    {u : ℂ} (hu : ‖u‖ = 1) :
    2 * δ ≤ C * ∑ i ∈ s, ‖1 - u * z i‖ ^ 2 := by
  have h : (∑ i ∈ s, w i * (u * z i).re) ≤ (∑ i ∈ s, w i) - δ := by
    have h' := Complex.re_le_norm (u * ∑ i ∈ s, (w i : ℂ) * z i)
    rw [norm_mul, hu, one_mul, mul_sum, Complex.re_sum] at h'
    refine le_trans (le_of_eq ?_) (h'.trans hd)
    apply sum_congr rfl
    intro i _
    rw [mul_left_comm u, Complex.re_ofReal_mul]
  calc
    _ ≤ 2 * ((∑ i ∈ s, w i) - ∑ i ∈ s, w i * (u * z i).re) := by linarith only [h]
    _ = ∑ i ∈ s, w i * ‖1 - u * z i‖ ^ 2 := by
      rw [← sum_sub_distrib, mul_sum]
      apply sum_congr rfl
      intro i hi
      rw [chord_sq (show ‖u * z i‖ = 1 by rw [norm_mul, hu, hz i hi, one_mul])]
      ring
    _ ≤ _ := by
      rw [mul_sum]
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (sq_nonneg _)

end Brocard.Draft.Split
