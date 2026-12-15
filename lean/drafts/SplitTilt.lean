import Mathlib

/-!
Claim I4.28. On any finite event one can undo the exponential change of
weights by integrating the exponential of the negative excess. Claim
B8.137 uses both inequalities below on a joint event near the cutoff.

Uncompiled draft. The normalizing constant K can be supplied by I4.27.
No symmetry or independence of the event and score is assumed.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset Real

variable {ι : Type*}

/-- With K the log moment, the inner sum uses the tilted weights. -/
theorem untilt (A : Finset ι) (p S : ι → ℝ) (t u K : ℝ) :
    ∑ i ∈ A, p i =
      exp (K - t * u) * ∑ i ∈ A, p i * exp (t * S i - K) * exp (-(t * (S i - u))) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  symm
  calc
    _ = p i * (exp (K - t * u) * exp (t * S i - K) * exp (-(t * (S i - u)))) := by ring
    _ = p i := by
      rw [← exp_add, ← exp_add,
        show K - t * u + (t * S i - K) + -(t * (S i - u)) = 0 by ring, exp_zero, mul_one]

theorem untilt_upper (A : Finset ι) (p S : ι → ℝ) {t u : ℝ} (K : ℝ)
    (ht : 0 ≤ t) (hp : ∀ i ∈ A, 0 ≤ p i) (hs : ∀ i ∈ A, u ≤ S i) :
    ∑ i ∈ A, p i ≤ exp (K - t * u) * ∑ i ∈ A, p i * exp (t * S i - K) := by
  rw [untilt A p S t u K]
  refine mul_le_mul_of_nonneg_left ?_ (exp_pos _).le
  apply sum_le_sum
  intro i hi
  exact mul_le_of_le_one_right (mul_nonneg (hp i hi) (exp_pos _).le)
    (exp_le_one_iff.mpr (neg_nonpos.mpr (mul_nonneg ht (sub_nonneg.mpr (hs i hi)))))

theorem untilt_lower (A : Finset ι) (p S : ι → ℝ) {t u δ : ℝ} (K : ℝ)
    (hp : ∀ i ∈ A, 0 ≤ p i) (hs : ∀ i ∈ A, t * (S i - u) ≤ δ) :
    exp (K - t * u - δ) * ∑ i ∈ A, p i * exp (t * S i - K) ≤ ∑ i ∈ A, p i := by
  rw [untilt A p S t u K, sub_eq_add_neg (K - t * u) δ, exp_add, mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (exp_pos _).le
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [mul_comm (exp (-δ))]
  exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (neg_le_neg (hs i hi)))
    (mul_nonneg (hp i hi) (exp_pos _).le)

end Brocard.Draft.Split
