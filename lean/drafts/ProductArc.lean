import Mathlib

/-!
Claim I4.24. For J > 0 the number of angles in an arc of radius 1/J is at most
four times the sum of the squared geometric sums divided by J².

Uncompiled draft. The kernel is written as a real double sum.
The character bound for the nonconstant harmonics remains in prose.
-/

set_option autoImplicit false

namespace Brocard.Draft.ProductSums

open Finset Real

private theorem kernel_eq (J : ℕ) (t : ℝ) :
    (∑ j ∈ range J, ∑ l ∈ range J, cos ((j : ℝ) * t - l * t)) =
      (∑ j ∈ range J, cos ((j : ℝ) * t)) ^ 2 + (∑ j ∈ range J, sin ((j : ℝ) * t)) ^ 2 := by
  simp only [cos_sub, sum_add_distrib, ← mul_sum, ← sum_mul, sq]

private theorem arc_point {J : ℕ} {t : ℝ} (h : (J : ℝ) * |t| ≤ 1) :
    (J : ℝ) ^ 2 ≤ 4 * ∑ j ∈ range J, ∑ l ∈ range J, cos ((j : ℝ) * t - l * t) := by
  have hl : (∑ _j ∈ range J, (1 / 2 : ℝ)) ≤ ∑ j ∈ range J, cos ((j : ℝ) * t) := by
    apply sum_le_sum
    intro j hj
    have hj' : (j : ℝ) ≤ J := by exact_mod_cast (mem_range.mp hj).le
    have ha : |(j : ℝ) * t| ≤ 1 := by
      rw [abs_mul, abs_of_nonneg (Nat.cast_nonneg j)]
      exact (mul_le_mul_of_nonneg_right hj' (abs_nonneg _)).trans h
    have hs := pow_le_pow_left₀ (abs_nonneg _) ha 2
    rw [sq_abs] at hs
    exact le_trans (by linarith only [hs]) one_sub_sq_div_two_le_cos
  rw [sum_const, card_range, nsmul_eq_mul] at hl
  have hs := pow_le_pow_left₀ (by positivity) hl 2
  rw [kernel_eq]
  linarith only [hs, sq_nonneg (∑ j ∈ range J, sin ((j : ℝ) * t))]

theorem arc_count {ι : Type*} {S A : Finset ι} (h : A ⊆ S) (θ : ι → ℝ) (J : ℕ)
    (ha : ∀ m ∈ A, (J : ℝ) * |θ m| ≤ 1) :
    (A.card : ℝ) * (J : ℝ) ^ 2 ≤
      4 * ∑ m ∈ S, ∑ j ∈ range J, ∑ l ∈ range J, cos ((j : ℝ) * θ m - l * θ m) := by
  let f := fun m => ∑ j ∈ range J, ∑ l ∈ range J, cos ((j : ℝ) * θ m - l * θ m)
  have h₁ : (∑ _m ∈ A, (J : ℝ) ^ 2) ≤ ∑ m ∈ A, 4 * f m :=
    sum_le_sum fun m hm => arc_point (ha m hm)
  rw [sum_const, nsmul_eq_mul, ← mul_sum] at h₁
  have h₂ : (∑ m ∈ A, f m) ≤ ∑ m ∈ S, f m := by
    apply sum_le_sum_of_subset_of_nonneg h
    intro m _ _
    dsimp only [f]
    rw [kernel_eq]
    positivity
  exact h₁.trans (mul_le_mul_of_nonneg_left h₂ (by norm_num))

end Brocard.Draft.ProductSums
