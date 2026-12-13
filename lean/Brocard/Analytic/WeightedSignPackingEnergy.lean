import Brocard.Analytic.AlignedPacking
import Mathlib

/-!
Claim C5.21. For weighted sign rows that agree on one coordinate of weight w,
a pairwise bound E below w gives K ≤ (M − E)/(w − E). When K is odd and
greater than one, the numerator improves to M − w. We allow any aligned set
of total weight w and prove the bound for empty families as well.
-/

namespace Brocard.Analytic

/-- The scalar packing bound after the nonempty-family energy inequality.

The positive row count is needed to cancel K; the strict gap E < w
is needed to divide by the aligned mass minus the pairwise ceiling.
-/
theorem weighted_sign_packing_of_energy
    {K M E w : ℝ}
    (hK : 0 < K)
    (hE : E < w)
    (henergy : K ^ 2 * w ≤ K * M + K * (K - 1) * E) :
    K ≤ (M - E) / (w - E) := by
  have hden : 0 < w - E := sub_pos.mpr hE
  apply (le_div_iff₀ hden).2
  by_contra hcontra
  have hstrict : 0 < K * (K * (w - E) - (M - E)) :=
    mul_pos hK (sub_pos.mpr (lt_of_not_ge hcontra))
  nlinarith only [henergy, hstrict]

/-- Natural row counts, including the empty family.

The mass condition w ≤ M handles the empty case. It is automatic when
M is the sum of nonnegative coordinate weights and w is one of them.
-/
theorem weighted_sign_packing_card_bound
    (K : ℕ) {M E w : ℝ}
    (hE : E < w)
    (hwM : w ≤ M)
    (henergy :
      (K : ℝ) ^ 2 * w ≤ (K : ℝ) * M + (K : ℝ) * ((K : ℝ) - 1) * E) :
    (K : ℝ) ≤ (M - E) / (w - E) := by
  by_cases hK : K = 0
  · subst K
    simp only [Nat.cast_zero]
    exact div_nonneg
      (sub_nonneg.mpr (le_trans (le_of_lt hE) hwM))
      (le_of_lt (sub_pos.mpr hE))
  · have hKr : (0 : ℝ) < (K : ℝ) := by
      exact_mod_cast (Nat.pos_of_ne_zero hK)
    exact weighted_sign_packing_of_energy hKr hE henergy

open Finset

/-- An odd column of signs has a nonzero integral sum. -/
theorem odd_column_square {ι : Type*} (rows : Finset ι) (s : ι → ℝ)
    (hu : ∀ i ∈ rows, s i ^ 2 = 1) (ho : Odd rows.card) :
    1 ≤ (∑ i ∈ rows, s i) ^ 2 := by
  classical
  let m := (rows.filter fun i => s i = 1).card
  have he : ∑ i ∈ rows, s i = 2 * (m : ℝ) - rows.card := by
    calc
      _ = ∑ i ∈ rows, (2 * (if s i = 1 then (1 : ℝ) else 0) - 1) := by
        apply sum_congr rfl
        intro i hi
        rcases sq_eq_one_iff.mp (hu i hi) with h | h <;> norm_num [h]
      _ = _ := by rw [sum_sub_distrib, ← mul_sum, sum_boole]; simp [m]
  obtain ⟨k, hk⟩ := ho
  rw [he, hk]
  push_cast
  rcases le_or_gt m k with hm | hm
  · have hc : (m : ℝ) ≤ k := by exact_mod_cast hm
    nlinarith [sq_nonneg ((m : ℝ) - k)]
  · have hc : (k : ℝ) + 1 ≤ m := by exact_mod_cast hm
    nlinarith [sq_nonneg ((m : ℝ) - k - 1)]

namespace SignPacking

/-- The actual sign-array theorem. In the odd case factor out K − 1,
rather than weakening the residual columns to zero. -/
theorem parity_bound {ι π : Type*} {rows : Finset ι} {coords fixed : Finset π}
    {sign : ι → π → ℝ} {weight : π → ℝ} {E : ℝ} (h : SignPacking rows coords fixed sign weight E)
    (hgap : E < ∑ p ∈ fixed, weight p) :
    let M := ∑ p ∈ coords, weight p
    let W := ∑ p ∈ fixed, weight p
    (rows.card : ℝ) ≤ (M - E) / (W - E) ∧
      (Odd rows.card → 1 < rows.card → (rows.card : ℝ) ≤ (M - W) / (W - E)) := by
  refine ⟨aligned_sign_packing h hgap, ?_⟩
  intro ho hk
  have hc : (1 : ℝ) < rows.card := by exact_mod_cast hk
  have henergy := h.residual (d := 1) fun p hp =>
    odd_column_square rows (fun i => sign i p) (fun i hi => h.unit i hi p hp) ho
  dsimp only at henergy
  apply (le_div_iff₀ (sub_pos.mpr hgap)).mpr
  apply (mul_le_mul_iff_right₀ (sub_pos.mpr hc)).mp
  linarith only [henergy]

end SignPacking

end Brocard.Analytic
