import Mathlib

/-!
Claim E3.119. From weight at least Bn+n in a finite selection
with deletions of weight at most Bn, at least n/(K L) elements
remain if each survivor has weight at most K L.

Uncompiled draft. The analytic supply of terminal intervals
and the bound on the individual weights are inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

theorem retained_weight {α : Type*} [DecidableEq α] (S D : Finset α) (w : α → ℝ)
    {n B K L : ℝ} (h : D ⊆ S) (hs : B * n + n ≤ ∑ p ∈ S, w p)
    (hd : ∑ p ∈ D, w p ≤ B * n) (hk : 0 < K * L)
    (hw : ∀ p ∈ S \ D, w p ≤ K * L) :
    n / (K * L) ≤ ((S \ D).card : ℝ) := by
  have hsum : ∑ p ∈ S \ D, w p ≤ ∑ _p ∈ S \ D, K * L := sum_le_sum hw
  rw [sum_sdiff_eq_sub h, sum_const, nsmul_eq_mul] at hsum
  exact (div_le_iff₀ hk).mpr (by linarith only [hs, hd, hsum])

end Brocard.Draft.CrossResidue
