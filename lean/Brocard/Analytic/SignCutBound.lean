import Brocard.Analytic.WeightedSignPackingEnergy

/-!
Claim C9.2. The weighted sign bound holds also for zero rows. The
parity improvement for odd K > 1 is equivalent to counting at most
⌊K²/4⌋ unordered disagreements per column.
-/

namespace Brocard.Analytic

open Finset

/-- For an odd number of rows a column retains at least one unit of
energy. For even rows the universal lower bound is zero. -/
theorem column_cut_floor {ι : Type*} (rows : Finset ι) (s : ι → ℝ)
    (hu : ∀ i ∈ rows, s i ^ 2 = 1) :
    (rows.card : ℝ) ^ 2 - 4 * ((rows.card ^ 2 / 4 : ℕ) : ℝ) ≤ (∑ i ∈ rows, s i) ^ 2 := by
  obtain ⟨r, hr | hr⟩ := Nat.even_or_odd' rows.card
  · have hd : rows.card ^ 2 / 4 = r ^ 2 := by
      rw [hr, mul_pow]
      norm_num
    rw [hd, hr]
    push_cast
    linarith only [sq_nonneg (∑ i ∈ rows, s i)]
  · have hd : rows.card ^ 2 / 4 = r ^ 2 + r := by
      rw [hr, show (2 * r + 1) ^ 2 = 4 * (r ^ 2 + r) + 1 by ring]
      omega
    refine le_trans ?_ (odd_column_square rows s hu ⟨r, hr⟩)
    rw [hd, hr]
    push_cast
    linarith

namespace SignPacking

/-- The quotient bounds and the sharp integral cut inequality, with
any collection of aligned columns in place of a distinguished one. -/
theorem cut_bound {ι π : Type*} {rows : Finset ι} {coords fixed : Finset π}
    {sign : ι → π → ℝ} {weight : π → ℝ} {E : ℝ} (h : SignPacking rows coords fixed sign weight E)
    (hgap : E < ∑ p ∈ fixed, weight p) :
    let M := ∑ p ∈ coords, weight p
    let W := ∑ p ∈ fixed, weight p
    let K : ℝ := rows.card
    K ≤ (M - E) / (W - E) ∧ (Odd rows.card → 1 < rows.card → K ≤ (M - W) / (W - E)) ∧
      K * (K - 1) * (M - E) ≤ 4 * ((rows.card ^ 2 / 4 : ℕ) : ℝ) * (M - W) := by
  have hq := h.parity_bound hgap
  refine ⟨hq.1, hq.2, ?_⟩
  have hr := h.residual fun p hp =>
    column_cut_floor rows (fun i => sign i p) (fun i hi => h.unit i hi p hp)
  dsimp only at hr ⊢
  linarith only [hr]

end SignPacking

end Brocard.Analytic
