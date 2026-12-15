import Brocard.Analytic.WeightedSignPackingEnergy

/-!
Claim E3.90, finite implication. A class of real character rows
with common signs on a set of primes has bounded size when its
pairwise correlations are smaller than the mass of that set.

Uncompiled draft. The bound allows zeros away from the set of
agreement. The analytic input from Dirichlet GRH is the explicit
correlation hypothesis. Neither GRH nor its analytic consequence is
proved or silently added here.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

/-- Count a family of agreeing rows, with zeros allowed at conductor primes. -/
theorem character_class_bound {ι π : Type*}
    (rows : Finset ι) (coords fixed : Finset π)
    (χ : ι → π → ℝ) (w : π → ℝ) (E : ℝ)
    (hsub : fixed ⊆ coords) (hw : ∀ p ∈ coords, 0 ≤ w p)
    (hdiag : ∀ i ∈ rows, ∀ p ∈ coords, χ i p ^ 2 ≤ 1)
    (hs : ∀ i ∈ rows, ∀ p ∈ fixed, χ i p ^ 2 = 1)
    (ha : ∀ i ∈ rows, ∀ j ∈ rows, ∀ p ∈ fixed, χ i p = χ j p)
    (hc : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j →
      ∑ p ∈ coords, w p * (χ i p * χ j p) ≤ E)
    (he : E < ∑ p ∈ fixed, w p) :
    (rows.card : ℝ) ≤ ((∑ p ∈ coords, w p) - E) / ((∑ p ∈ fixed, w p) - E) := by
  classical
  apply Brocard.Analytic.weighted_sign_packing_card_bound rows.card he
    (sum_le_sum_of_subset_of_nonneg hsub fun p hp _ => hw p hp)
  let M := ∑ p ∈ coords, w p
  let C (i j : ι) := ∑ p ∈ coords, w p * (χ i p * χ j p)
  have hrow (i : ι) (hi : i ∈ rows) : ∑ j ∈ rows, C i j ≤ rows.card * E + (M - E) := by
    have hii : C i i ≤ M := by
      apply sum_le_sum
      intro p hp
      rw [← pow_two]
      exact mul_le_of_le_one_right (hw p hp) (hdiag i hi p hp)
    calc
      _ ≤ ∑ j ∈ rows, (E + if i = j then M - E else 0) := by
        apply sum_le_sum
        intro j hj
        by_cases hij : i = j
        · subst j
          rw [if_pos rfl, show E + (M - E) = M by ring]
          exact hii
        · simpa [C, hij] using hc i hi j hj hij
      _ = _ := by simp [sum_add_distrib, hi]
  have hcol (p : π) (hp : p ∈ fixed) :
      (∑ i ∈ rows, χ i p) ^ 2 = (rows.card : ℝ) ^ 2 := by
    rcases rows.eq_empty_or_nonempty with h | ⟨j, hj⟩
    · simp [h]
    rw [sum_congr rfl (fun i hi => ha i hi j hj p hp), sum_const,
      nsmul_eq_mul, mul_pow, hs j hj p hp, mul_one]
  calc
    _ = ∑ p ∈ fixed, w p * (∑ i ∈ rows, χ i p) ^ 2 := by
      rw [mul_comm, sum_mul]
      exact sum_congr rfl fun p hp => by rw [hcol p hp]
    _ ≤ ∑ p ∈ coords, w p * (∑ i ∈ rows, χ i p) ^ 2 :=
      sum_le_sum_of_subset_of_nonneg hsub fun p hp _ => mul_nonneg (hw p hp) (sq_nonneg _)
    _ = ∑ p ∈ coords, ∑ i ∈ rows, ∑ j ∈ rows, w p * (χ i p * χ j p) := by
      apply sum_congr rfl
      intro p _
      rw [pow_two, sum_mul_sum]
      simp only [mul_sum]
    _ = ∑ i ∈ rows, ∑ p ∈ coords, ∑ j ∈ rows, w p * (χ i p * χ j p) := sum_comm
    _ = ∑ i ∈ rows, ∑ j ∈ rows, C i j := sum_congr rfl fun _ _ => sum_comm
    _ ≤ ∑ _i ∈ rows, (rows.card * E + (M - E)) := sum_le_sum hrow
    _ = _ := by rw [sum_const, nsmul_eq_mul]; dsimp only [M]; ring

end Brocard.Draft.CrossResidue
