import Mathlib

/-!
Claim E3.116. A common squared norm bound on each pair of
row and column blocks gives the full bound with an extra
factor equal to the product of the two block counts.

Uncompiled draft. The coefficient energy in column block c
is E c. The complex row sums from that block are a c.
The estimates on individual pairs are hypotheses.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Finset

theorem block_norm {ρ γ ι : Type*} (R : Finset ρ) (C : Finset γ) (U : ρ → Finset ι)
    (a : γ → ι → ℂ) (E : γ → ℝ) {B : ℝ}
    (h : ∀ r ∈ R, ∀ c ∈ C, ∑ x ∈ U r, ‖a c x‖ ^ 2 ≤ B * E c) :
    (∑ r ∈ R, ∑ x ∈ U r, ‖∑ c ∈ C, a c x‖ ^ 2) ≤
      R.card * (C.card * (B * ∑ c ∈ C, E c)) := by
  have hc (x : ι) : ‖∑ c ∈ C, a c x‖ ^ 2 ≤ (C.card : ℝ) * ∑ c ∈ C, ‖a c x‖ ^ 2 :=
    (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le C (fun c => a c x)) 2).trans
      sq_sum_le_card_mul_sum_sq
  rw [← nsmul_eq_mul, ← sum_const]
  apply sum_le_sum
  intro r hr
  refine (sum_le_sum (s := U r) (fun x _ => hc x)).trans ?_
  rw [← mul_sum, sum_comm]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  rw [mul_sum]
  exact sum_le_sum (h r hr)

end Brocard.Draft.QuadraticSieve
