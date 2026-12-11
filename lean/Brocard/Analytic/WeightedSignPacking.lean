import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Claim C5.13. Suppose finitely many weighted sign vectors agree at one
coordinate. If that coordinate has weight greater than the upper bound on
correlations between distinct vectors, its excess weight bounds their number. -/

namespace Brocard.Analytic

open Finset

/-- For nonnegative coordinate weights, compare the contribution of the
aligned coordinate with the sum of all pairwise correlations. -/
theorem weighted_sign_packing {ι π : Type*} (rows : Finset ι) (coords : Finset π)
    (sign : ι → π → ℝ) (weight : π → ℝ) (p₀ : π) (E : ℝ)
    (hp : p₀ ∈ coords) (hw : ∀ p ∈ coords, 0 ≤ weight p)
    (hsign : ∀ i ∈ rows, ∀ p ∈ coords, sign i p ^ 2 = 1)
    (halign : ∀ i ∈ rows, sign i p₀ = 1)
    (hcorr : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j →
      ∑ p ∈ coords, weight p * (sign i p * sign j p) ≤ E)
    (hheavy : E < weight p₀) :
    (rows.card : ℝ) * (weight p₀ - E) ≤ (∑ p ∈ coords, weight p) - E := by
  classical
  let corr (i j : ι) := ∑ p ∈ coords, weight p * (sign i p * sign j p)
  let M := ∑ p ∈ coords, weight p
  have hdiag (i : ι) (hi : i ∈ rows) : corr i i = M := by
    apply sum_congr rfl
    intro p hp'
    rw [← pow_two, hsign i hi p hp', mul_one]
  have hrow (i : ι) (hi : i ∈ rows) :
      ∑ j ∈ rows, corr i j ≤ rows.card * E + (M - E) := by
    calc
      _ ≤ ∑ j ∈ rows, (E + if i = j then M - E else 0) := by
        apply sum_le_sum
        intro j hj
        by_cases hij : i = j
        · subst j
          simp [hdiag i hi]
        · simpa [hij] using hcorr i hi j hj hij
      _ = _ := by simp [sum_add_distrib, hi]
  have hgram :
      ∑ i ∈ rows, ∑ j ∈ rows, corr i j =
        ∑ p ∈ coords, weight p * (∑ i ∈ rows, sign i p) ^ 2 := by
    calc
      _ = ∑ i ∈ rows, ∑ p ∈ coords, ∑ j ∈ rows, weight p * (sign i p * sign j p) :=
        sum_congr rfl (fun _ _ => sum_comm)
      _ = ∑ p ∈ coords, ∑ i ∈ rows, ∑ j ∈ rows, weight p * (sign i p * sign j p) :=
        sum_comm
      _ = _ := by
        apply sum_congr rfl
        intro p _
        rw [pow_two, sum_mul_sum]
        simp only [mul_sum]
  have hsum : ∑ i ∈ rows, sign i p₀ = (rows.card : ℝ) := by
    calc
      _ = ∑ _i ∈ rows, (1 : ℝ) := sum_congr rfl halign
      _ = _ := by simp
  have hbounds : weight p₀ * (rows.card : ℝ) ^ 2 ≤
      rows.card * (rows.card * E + (M - E)) := by
    calc
      _ = weight p₀ * (∑ i ∈ rows, sign i p₀) ^ 2 := by rw [hsum]
      _ ≤ ∑ p ∈ coords, weight p * (∑ i ∈ rows, sign i p) ^ 2 :=
        single_le_sum (fun p hp' =>
          mul_nonneg (hw p hp') (sq_nonneg (∑ i ∈ rows, sign i p))) hp
      _ = _ := hgram.symm
      _ ≤ ∑ _i ∈ rows, (rows.card * E + (M - E)) := sum_le_sum hrow
      _ = _ := by simp
  by_cases hempty : rows = ∅
  · have hmass : weight p₀ ≤ M := single_le_sum hw hp
    simpa [hempty, M] using sub_nonneg.mpr (hheavy.le.trans hmass)
  · have hcard : (0 : ℝ) < rows.card := by
      exact_mod_cast card_pos.mpr (nonempty_iff_ne_empty.mpr hempty)
    have hcancel : (rows.card : ℝ) * weight p₀ ≤ rows.card * E + (M - E) := by
      apply (mul_le_mul_iff_right₀ hcard).mp
      convert hbounds using 1
      ring
    change (rows.card : ℝ) * (weight p₀ - E) ≤ M - E
    linarith [mul_sub (rows.card : ℝ) (weight p₀) E]

end Brocard.Analytic
