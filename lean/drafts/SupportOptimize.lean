import Mathlib

/-!
Claim B8.123 and Claim B8.131. A common threshold gives an exact expression for the
total weight minus twice the K largest weights. Maximizing the
summands separately and then the threshold yields an optimum.

Uncompiled draft. All weights here are logarithms. The last lemma
uses the order statistic of an arbitrary competing selection, so the
outer optimum need only be compared with scores at allowed thresholds.
The same comparison applies to weights with expanded exponent limits.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

/-- Logarithm of the score at a proposed threshold. -/
noncomputable def thresholdScore (S : Finset ℕ) (K : ℕ) (x : ℕ → ℝ) (t : ℝ) : ℝ :=
  (∑ i ∈ S, min (x i) (2 * t - x i)) - 2 * (K : ℝ) * t

/-- We charge the K weights on C. This inequality needs no ordering. -/
theorem score_bound {S C : Finset ℕ} (h : C ⊆ S) (x : ℕ → ℝ) (t : ℝ) :
    thresholdScore S C.card x t ≤ (∑ i ∈ S, x i) - 2 * ∑ i ∈ C, x i := by
  let f := fun i => min (x i) (2 * t - x i)
  have ha : ∑ i ∈ S \ C, f i ≤ ∑ i ∈ S \ C, x i :=
    sum_le_sum fun _ _ => min_le_left _ _
  have hb : ∑ i ∈ C, f i ≤ ∑ i ∈ C, (2 * t - x i) :=
    sum_le_sum fun _ _ => min_le_right _ _
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at hb
  change (∑ i ∈ S, f i) - _ ≤ _
  linarith only [ha, hb, sum_sdiff h (f := f), sum_sdiff h (f := x)]

/-- Ties may occur on either side of the cut. -/
theorem score_at_cut {S C : Finset ℕ} {x : ℕ → ℝ} {t : ℝ} (h : C ⊆ S)
    (hi : ∀ i ∈ C, t ≤ x i) (lo : ∀ i ∈ S \ C, x i ≤ t) :
    thresholdScore S C.card x t = (∑ i ∈ S, x i) - 2 * ∑ i ∈ C, x i := by
  let f := fun i => min (x i) (2 * t - x i)
  have ha : ∑ i ∈ S \ C, f i = ∑ i ∈ S \ C, x i := by
    apply sum_congr rfl
    intro i h₁
    exact min_eq_left (by linarith only [lo i h₁])
  have hb : ∑ i ∈ C, f i = ∑ i ∈ C, (2 * t - x i) := by
    apply sum_congr rfl
    intro i h₁
    exact min_eq_right (by linarith only [hi i h₁])
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at hb
  change (∑ i ∈ S, f i) - _ = _
  linarith only [ha, hb, sum_sdiff h (f := f), sum_sdiff h (f := x)]

/-- Here x maximizes at t, w gives the local maxima at u, and y is the competitor. -/
theorem optimizer_dominates {S C D : Finset ℕ} {x y w : ℕ → ℝ} {t u : ℝ}
    (hc : C ⊆ S) (hd : D ⊆ S) (hk : D.card = C.card)
    (hi : ∀ i ∈ D, u ≤ y i) (lo : ∀ i ∈ S \ D, y i ≤ u)
    (hlocal : ∀ i ∈ S, min (y i) (2 * u - y i) ≤ min (w i) (2 * u - w i))
    (hmax : thresholdScore S C.card w u ≤ thresholdScore S C.card x t) :
    (∑ i ∈ S, y i) - 2 * ∑ i ∈ D, y i ≤ (∑ i ∈ S, x i) - 2 * ∑ i ∈ C, x i := by
  rw [← score_at_cut hd hi lo, hk]
  apply le_trans _ (hmax.trans (score_bound hc x t))
  exact sub_le_sub (sum_le_sum hlocal) le_rfl

end Brocard.Draft.Support
