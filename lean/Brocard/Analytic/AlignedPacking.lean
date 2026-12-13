import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Claim C6.2. If a family of sign rows agrees on coordinates of combined
weight W and has pairwise correlations at most E < W, its cardinality
is at most (M − E)/(W − E), where M is the total weight.
-/

namespace Brocard.Analytic

open Finset

/-- A common set of aligned coordinates. The signs there can be negative.
Rows are indexed, so the off-diagonal condition refers to distinct indices. -/
structure SignPacking {ι π : Type*} (rows : Finset ι) (coords fixed : Finset π)
    (sign : ι → π → ℝ) (weight : π → ℝ) (E : ℝ) : Prop where
  subset : fixed ⊆ coords
  nonneg : ∀ p ∈ coords, 0 ≤ weight p
  unit : ∀ i ∈ rows, ∀ p ∈ coords, sign i p ^ 2 = 1
  aligned : ∀ i ∈ rows, ∀ j ∈ rows, ∀ p ∈ fixed, sign i p = sign j p
  corr : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j →
    ∑ p ∈ coords, weight p * (sign i p * sign j p) ≤ E

variable {ι π : Type*} {rows : Finset ι} {coords fixed : Finset π}
  {sign : ι → π → ℝ} {weight : π → ℝ} {E : ℝ}

/-- The total of the squared column sums, with the original weights,
is bounded by the diagonal mass and the off-diagonal ceiling. -/
theorem SignPacking.energy (h : SignPacking rows coords fixed sign weight E) :
    ∑ p ∈ coords, weight p * (∑ i ∈ rows, sign i p) ^ 2 ≤
      rows.card * ((rows.card : ℝ) * E + ((∑ p ∈ coords, weight p) - E)) := by
  classical
  let corr (i j : ι) := ∑ p ∈ coords, weight p * (sign i p * sign j p)
  let M := ∑ p ∈ coords, weight p
  have hdiag (i : ι) (hi : i ∈ rows) : corr i i = M := by
    apply sum_congr rfl
    intro p hp
    rw [← pow_two, h.unit i hi p hp, mul_one]
  have hrow (i : ι) (hi : i ∈ rows) :
      ∑ j ∈ rows, corr i j ≤ rows.card * E + (M - E) := by
    calc
      _ ≤ ∑ j ∈ rows, (E + if i = j then M - E else 0) := by
        apply sum_le_sum
        intro j hj
        by_cases hij : i = j
        · subst j
          simp [hdiag i hi]
        · simpa [hij] using h.corr i hi j hj hij
      _ = _ := by simp [sum_add_distrib, hi]
  calc
    _ = ∑ p ∈ coords, ∑ i ∈ rows, ∑ j ∈ rows, weight p * (sign i p * sign j p) := by
      apply sum_congr rfl
      intro p _
      rw [pow_two, sum_mul_sum]
      simp only [mul_sum]
    _ = ∑ i ∈ rows, ∑ p ∈ coords, ∑ j ∈ rows, weight p * (sign i p * sign j p) :=
      sum_comm
    _ = ∑ i ∈ rows, ∑ j ∈ rows, corr i j := sum_congr rfl (fun _ _ => sum_comm)
    _ ≤ ∑ _i ∈ rows, (rows.card * E + (M - E)) := sum_le_sum hrow
    _ = _ := by simp [M]

/-- Every residual column contributes at least its weight times the
common lower bound d. Fixed columns contribute their full squared sum. -/
theorem SignPacking.residual (h : SignPacking rows coords fixed sign weight E)
    {d : ℝ} (hd : ∀ p ∈ coords, d ≤ (∑ i ∈ rows, sign i p) ^ 2) :
    let M := ∑ p ∈ coords, weight p
    let W := ∑ p ∈ fixed, weight p
    W * (rows.card : ℝ) ^ 2 + (M - W) * d ≤ rows.card * (rows.card * E + (M - E)) := by
  classical
  have exactCol (p : π) (hp : p ∈ fixed) :
      (∑ i ∈ rows, sign i p) ^ 2 = (rows.card : ℝ) ^ 2 := by
    rcases rows.eq_empty_or_nonempty with he | ⟨j, hj⟩
    · simp [he]
    rw [sum_congr rfl (fun i hi => h.aligned i hi j hj p hp), sum_const,
      nsmul_eq_mul, mul_pow, h.unit j hj p (h.subset hp), mul_one]
  dsimp only
  apply le_trans _ h.energy
  rw [← sum_sdiff_eq_sub h.subset, ← sum_sdiff
    (f := fun p => weight p * (∑ i ∈ rows, sign i p) ^ 2) h.subset,
    sum_mul, sum_mul, add_comm (∑ _p ∈ coords \ fixed, _) _]
  apply add_le_add
  · exact le_of_eq (sum_congr rfl (fun p hp => by rw [exactCol p hp]))
  · exact sum_le_sum fun p hp => mul_le_mul_of_nonneg_left
      (hd p (mem_sdiff.mp hp).1) (h.nonneg p (mem_sdiff.mp hp).1)

/-- The weighted packing bound, including the empty family. -/
theorem aligned_sign_packing (h : SignPacking rows coords fixed sign weight E)
    (hgap : E < ∑ p ∈ fixed, weight p) :
    (rows.card : ℝ) ≤ ((∑ p ∈ coords, weight p) - E) / ((∑ p ∈ fixed, weight p) - E) := by
  apply (le_div_iff₀ (sub_pos.mpr hgap)).mpr
  rcases rows.eq_empty_or_nonempty with he | hn
  · have hm := sum_le_sum_of_subset_of_nonneg h.subset (fun p hp _ => h.nonneg p hp)
    simpa [he] using sub_nonneg.mpr (hgap.le.trans hm)
  have hc : (0 : ℝ) < rows.card := by exact_mod_cast card_pos.mpr hn
  have hl := h.residual (d := 0) (fun _ _ => sq_nonneg _)
  dsimp only at hl
  apply (mul_le_mul_iff_right₀ hc).mp
  linarith only [hl]

end Brocard.Analytic
