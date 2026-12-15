import Mathlib

/-!
Claim B8.115. Replacing one weight function by a uniformly close one
changes the value attained by taking the largest s weights by at
most twice s times the uniform error when we compare the two
selections in the original weights.

Uncompiled draft. Use this with the normalized factorial weights
and their decreasing prime-size approximation. The analytic error
estimate and the prime counts are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

private theorem compare_sums {ι : Type*} (S : Finset ι) {w v : ι → ℝ} {ε : ℝ}
    (h : ∀ i ∈ S, w i - v i ≤ ε) :
    (∑ i ∈ S, w i) - (∑ i ∈ S, v i) ≤ (S.card : ℝ) * ε := by
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ _i ∈ S, ε := sum_le_sum h
    _ = _ := by rw [sum_const, nsmul_eq_mul]

theorem sorting_loss {ι : Type*} (S T : Finset ι) {w v : ι → ℝ} {ε : ℝ}
    (hc : S.card = T.card)
    (hs : ∀ i ∈ S, |w i - v i| ≤ ε) (ht : ∀ i ∈ T, |w i - v i| ≤ ε)
    (hw : ∑ i ∈ T, w i ≤ ∑ i ∈ S, w i)
    (hv : ∑ i ∈ S, v i ≤ ∑ i ∈ T, v i) :
    0 ≤ (∑ i ∈ S, w i) - (∑ i ∈ T, w i) ∧
      (∑ i ∈ S, w i) - (∑ i ∈ T, w i) ≤ 2 * (S.card : ℝ) * ε := by
  have h₁ := compare_sums (w := w) (v := v) (ε := ε) S
    (fun i hi => (abs_le.mp (hs i hi)).2)
  have h₂ := compare_sums (w := v) (v := w) (ε := ε) T
    (fun i hi => by linarith only [(abs_le.mp (ht i hi)).1])
  rw [← hc] at h₂
  exact ⟨sub_nonneg.mpr hw, by linarith only [h₁, h₂, hv]⟩

end Brocard.Draft.Support
