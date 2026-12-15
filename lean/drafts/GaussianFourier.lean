import Mathlib

/-!
Claim E3.109. A finite Fourier eigenvalue identity for the
character weights gives a Gaussian summation formula with the
reciprocal scale.

Uncompiled draft. Use the shifts j/q, a = (M/q)^2 and κ = √q.
The Gauss sum is an input. The left side is already grouped
by residues and scaled by 1 / √a. The zero term, truncation
and the decomposition by squarefree parts are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Complex Finset
open scoped Real

private lemma summable_phase {a : ℂ} (ha : 0 < a.re) (x : ℂ) :
    Summable (fun k : ℤ =>
      cexp (-π * a * (k : ℂ) ^ 2 + 2 * π * (-I * x) * k)) := by
  have ht : 0 < (I * a).im := by rw [I_mul_im]; exact ha
  refine ((summable_jacobiTheta₂_term_iff (-x) (I * a)).mpr ht).congr ?_
  intro k
  unfold jacobiTheta₂_term
  apply congrArg Complex.exp
  rw [show (π : ℂ) * I * (k : ℂ) ^ 2 * (I * a) =
    π * a * (k : ℂ) ^ 2 * I ^ 2 by ring, I_sq]
  ring

theorem gaussian_fourier {ι : Type*} (s : Finset ι)
    (c x : ι → ℂ) (χ : ℤ → ℂ) (κ : ℂ) {a : ℂ} (ha : 0 < a.re)
    (hG : ∀ k : ℤ, (∑ j ∈ s, c j * cexp (2 * π * (-I * x j) * k)) = κ * χ k) :
    (∑ j ∈ s, c j * (1 / a ^ (1 / 2 : ℂ) *
      ∑' n : ℤ, cexp (-π / a * ((n : ℂ) + x j) ^ 2))) =
      κ * ∑' k : ℤ, χ k * cexp (-π * a * (k : ℂ) ^ 2) := by
  let f (j : ι) (k : ℤ) :=
    c j * cexp (-π * a * (k : ℂ) ^ 2 + 2 * π * (-I * x j) * k)
  have hf : ∀ j ∈ s, Summable (f j) :=
    fun j _ => (summable_phase ha (x j)).mul_left _
  calc
    _ = ∑ j ∈ s, ∑' k, f j k := by
      refine sum_congr rfl fun j _ => ?_
      dsimp only [f]
      have he : I * (-I * x j) = x j := by
        rw [← mul_assoc, mul_neg, I_mul_I, neg_neg, one_mul]
      rw [tsum_mul_left, Complex.tsum_exp_neg_quadratic ha (-I * x j), he]
    _ = ∑' k, ∑ j ∈ s, f j k := (Summable.tsum_finsetSum hf).symm
    _ = _ := by
      rw [← tsum_mul_left]
      refine tsum_congr fun k => ?_
      rw [← mul_assoc, ← hG k, sum_mul]
      refine sum_congr rfl fun j _ => ?_
      dsimp only [f]
      rw [Complex.exp_add]
      ring

end Brocard.Draft.QuadraticSieve
