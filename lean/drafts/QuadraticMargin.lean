import Mathlib

/-!
Claim C10.53. A symmetric matrix within E in each entry of a diagonal
matrix with diagonal at least a is positive definite if n E < a.

Uncompiled draft of the quadratic form estimate. The triangular test
in TriangularMargin supplies these bounds after congruence.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Matrix Finset

/-- The form loses at most n times the entry error on the unit sphere. -/
theorem posDef_of_entry_margin {n : ℕ} {G : Matrix (Fin n) (Fin n) ℝ}
    (hG : G.IsHermitian) (d : Fin n → ℝ) {E a : ℝ} (hE : 0 ≤ E)
    (hd : ∀ i, a ≤ d i) (hmargin : n * E < a)
    (h : ∀ i j, |G i j - (if i = j then d i else 0)| ≤ E) :
    G.PosDef := by
  refine ⟨hG, fun x hx => ?_⟩
  have hpos : 0 < ∑ i, x i ^ 2 := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hx
    exact Finset.sum_pos' (fun j _ => sq_nonneg (x j))
      ⟨i, mem_univ i, sq_pos_of_ne_zero (show x i ≠ 0 from hi)⟩
  have hcs : (∑ i, |x i|) ^ 2 ≤ n * ∑ i, x i ^ 2 := by
    simpa only [card_univ, Fintype.card_fin, sq_abs] using
      (sq_sum_le_card_mul_sum_sq (s := univ) (f := fun i => |x i|))
  have hterm (i j : Fin n) :
      (if i = j then a * x i ^ 2 else 0) - E * |x i| * |x j| ≤
        x i * (G i j * x j) := by
    have herr : |(G i j - (if i = j then d i else 0)) * x i * x j| ≤
        E * |x i| * |x j| := by
      rw [abs_mul, abs_mul]
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (h i j) (abs_nonneg _)) (abs_nonneg _)
    have hlo := (abs_le.mp herr).1
    by_cases hij : i = j
    · subst j
      rw [if_pos rfl] at hlo ⊢
      nlinarith only [hlo, mul_le_mul_of_nonneg_right (hd i) (sq_nonneg (x i))]
    · rw [if_neg hij] at hlo ⊢
      nlinarith only [hlo]
  have hrow (i : Fin n) :
      a * x i ^ 2 - E * |x i| * (∑ j, |x j|) ≤ x i * (G *ᵥ x) i := by
    have hs := Finset.sum_le_sum (s := univ) (fun j _ => hterm i j)
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at hs
    simpa [Matrix.mulVec, dotProduct] using hs
  have hsum := Finset.sum_le_sum (s := univ) (fun i _ => hrow i)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul,
    ← Finset.mul_sum] at hsum
  rw [star_trivial]
  refine lt_of_lt_of_le ?_ hsum
  nlinarith only [mul_lt_mul_of_pos_right hmargin hpos,
    mul_le_mul_of_nonneg_left hcs hE]

end Brocard.Draft.Kernel
