import drafts.QuadraticMargin

/-!
Claim C10.53. A unit lower triangular A with row norms at most B
certifies that D is positive definite when AD has diagonal ≥ a,
strict lower entries of absolute value ≤ e and a > n B e.

Uncompiled draft. All matrices are real, and row norms here are sums
of absolute values. Symmetry is expressed by IsHermitian.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Matrix Finset

variable {n : ℕ} {A M D : Matrix (Fin n) (Fin n) ℝ} {B e a : ℝ}

private theorem residual_bound
    (ht : ∀ i j, i < j → A i j = 0) (hr : ∀ i, ∑ k, |A i k| ≤ B)
    (he : 0 ≤ e) (hl : ∀ i k, k < i → |M i k| ≤ e)
    (i j : Fin n) (hji : j ≤ i) :
    |(M * Aᴴ) i j - M i i * A j i| ≤ e * B := by
  have hterm (k : Fin n) :
      |M i k * A j k - (if k = i then M i i * A j i else 0)| ≤ e * |A j k| := by
    by_cases hk : k = i
    · subst k
      simpa using mul_nonneg he (abs_nonneg (A j i))
    rw [if_neg hk, sub_zero, abs_mul]
    rcases lt_or_gt_of_ne hk with hki | hik
    · exact mul_le_mul_of_nonneg_right (hl i k hki) (abs_nonneg _)
    · simp [ht j k (lt_of_le_of_lt hji hik)]
  have hs := (Finset.abs_sum_le_sum_abs
    (fun k => M i k * A j k - (if k = i then M i i * A j i else 0)) univ).trans
    (Finset.sum_le_sum fun k _ => hterm k)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at hs
  simpa [Matrix.mul_apply] using hs.trans (mul_le_mul_of_nonneg_left (hr j) he)

/-- Certify positive definiteness using just the lower half of the product. -/
theorem triangular_margin (hD : D.IsHermitian)
    (ht : ∀ i j, i < j → A i j = 0) (hu : ∀ i, A i i = 1)
    (hr : ∀ i, ∑ k, |A i k| ≤ B) (hB : 0 ≤ B) (he : 0 ≤ e)
    (hp : ∀ i, a ≤ (A * D) i i)
    (hl : ∀ i k, k < i → |(A * D) i k| ≤ e)
    (hmargin : n * B * e < a) : D.PosDef := by
  have hG := Matrix.isHermitian_mul_mul_conjTranspose A hD
  have hlow (i j : Fin n) (hji : j < i) : |(A * D * Aᴴ) i j| ≤ e * B := by
    simpa [ht j i hji] using residual_bound ht hr he hl i j hji.le
  have hg : (A * D * Aᴴ).PosDef := by
    refine posDef_of_entry_margin hG (fun i => (A * D) i i) (mul_nonneg he hB) hp
      (by nlinarith only [hmargin]) ?_
    intro i j
    rcases lt_trichotomy j i with hji | hji | hij
    · simpa [hji.ne'] using hlow i j hji
    · subst j
      simpa [hu i] using residual_bound ht hr he hl i i le_rfl
    · have hs : (A * D * Aᴴ) i j = (A * D * Aᴴ) j i := by
        simpa using hG.apply j i
      simpa [hs, hij.ne] using hlow j i hij
  have ht' : A.BlockTriangular OrderDual.toDual := by
    intro i j hij
    exact ht i j hij
  have hd : IsUnit A.det := by
    rw [Matrix.det_of_lowerTriangular A ht']
    simp [hu]
  have hinj : Function.Injective (A⁻¹).vecMul :=
    Matrix.vecMul_injective_iff_isUnit.mpr
      (Matrix.isUnit_nonsing_inv_iff.mpr ((Matrix.isUnit_iff_isUnit_det A).mpr hd))
  have back : A⁻¹ * (A * D * Aᴴ) * (A⁻¹)ᴴ = D := by
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul A hd,
      Matrix.one_mul, Matrix.mul_assoc, ← Matrix.conjTranspose_mul,
      Matrix.nonsing_inv_mul A hd, Matrix.conjTranspose_one, Matrix.mul_one]
  have hback := hg.mul_mul_conjTranspose_same hinj
  rw [back] at hback
  exact hback

end Brocard.Draft.Kernel
