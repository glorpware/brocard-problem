import drafts.PhaseGap

/-!
Claims I4.31 and I4.37. If many unit phases have principal angles
outside a small arc then their total squared distance from one
has an explicit lower bound.

Uncompiled draft. The counts of separated primes are external to
this step. No assumptions on the other terms are needed.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset Real

theorem band_chords {ι : Type*} {s a : Finset ι} (ha : a ⊆ s)
    (z : ι → ℂ) (θ : ι → ℝ) {δ : ℝ} (hd : 0 ≤ δ)
    (hz : ∀ i ∈ a, ‖z i‖ = 1) (hr : ∀ i ∈ a, (z i).re = cos (θ i))
    (ht : ∀ i ∈ a, δ ≤ |θ i| ∧ |θ i| ≤ π) :
    (a.card : ℝ) * (4 / π ^ 2 * δ ^ 2) ≤ ∑ i ∈ s, ‖1 - z i‖ ^ 2 := by
  have hl : (∑ _i ∈ a, 4 / π ^ 2 * δ ^ 2) ≤ ∑ i ∈ a, ‖1 - z i‖ ^ 2 := by
    apply sum_le_sum
    intro i hi
    rw [chord_sq (hz i hi), hr i hi]
    obtain ⟨h₁, h₂⟩ := ht i hi
    have hs := pow_le_pow_left₀ hd h₁ 2
    rw [sq_abs] at hs
    have hm := mul_le_mul_of_nonneg_left hs (by positivity : 0 ≤ 2 / π ^ 2)
    have hc := cos_le_one_sub_mul_cos_sq h₂
    simp only [div_eq_mul_inv] at hm hc ⊢
    linarith only [hm, hc]
  rw [sum_const, nsmul_eq_mul] at hl
  exact hl.trans (sum_le_sum_of_subset_of_nonneg ha (fun _ _ _ => sq_nonneg _))

end Brocard.Draft.Split
