import Brocard.Analytic.WeightedSignPackingEnergy

/-!
Claim B8.105, finite step. Rows with small pairwise correlations and
a common positive projection on a single vector have bounded cardinality.

Uncompiled draft. In the application the rows are signs multiplied by
square roots of the prime weights. The vector can be a centered band
indicator. Uniform prime and factorial estimates are separate inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset
open scoped InnerProductSpace

/-- Replace a fixed common coordinate in C5.21 by a lower bound on
the inner product with an arbitrary nonzero vector. -/
theorem projection_bound {ι V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (s : Finset ι) (x : ι → V) (u : V) {A M E : ℝ} (hs : s.Nonempty)
    (hu : 0 < ⟪u, u⟫_ℝ) (ha : 0 ≤ A)
    (hproj : ∀ i ∈ s, A ≤ ⟪u, x i⟫_ℝ)
    (hsize : ∀ i ∈ s, ⟪x i, x i⟫_ℝ ≤ M)
    (hpair : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪x i, x j⟫_ℝ ≤ E)
    (hgap : E < A ^ 2 / ⟪u, u⟫_ℝ) :
    (s.card : ℝ) ≤ (M - E) / (A ^ 2 / ⟪u, u⟫_ℝ - E) := by
  classical
  let v := ∑ i ∈ s, x i
  have hK : 0 < (s.card : ℝ) := by exact_mod_cast card_pos.mpr hs
  have hlow : (s.card : ℝ) * A ≤ ⟪u, v⟫_ℝ := by
    simpa only [v, inner_sum, sum_const, nsmul_eq_mul] using sum_le_sum hproj
  have hrow (i : ι) (hi : i ∈ s) :
      ∑ j ∈ s, ⟪x i, x j⟫_ℝ ≤ s.card * E + (M - E) := by
    calc
      _ ≤ ∑ j ∈ s, (E + if i = j then M - E else 0) := by
        apply sum_le_sum
        intro j hj
        by_cases hij : i = j
        · subst j
          rw [if_pos rfl]
          linarith only [hsize i hi]
        · simpa [hij] using hpair i hi j hj hij
      _ = _ := by simp [sum_add_distrib, hi]
  have hupper : ⟪v, v⟫_ℝ ≤ s.card * M + s.card * ((s.card : ℝ) - 1) * E := by
    dsimp only [v]
    simp_rw [sum_inner, inner_sum]
    refine (sum_le_sum hrow).trans ?_
    rw [sum_const, nsmul_eq_mul]
    exact le_of_eq (by ring)
  apply Brocard.Analytic.weighted_sign_packing_of_energy hK hgap
  calc
    (s.card : ℝ) ^ 2 * (A ^ 2 / ⟪u, u⟫_ℝ) =
        ((s.card : ℝ) * A) ^ 2 / ⟪u, u⟫_ℝ := by rw [mul_pow, mul_div_assoc]
    _ ≤ ⟪v, v⟫_ℝ := by
      apply (div_le_iff₀ hu).mpr
      rw [mul_comm ⟪v, v⟫_ℝ, pow_two]
      have hnonneg := mul_nonneg hK.le ha
      exact (mul_self_le_mul_self hnonneg hlow).trans (real_inner_mul_inner_self_le u v)
    _ ≤ _ := hupper

end Brocard.Draft.Support
