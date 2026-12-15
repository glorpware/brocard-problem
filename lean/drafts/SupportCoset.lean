import drafts.SupportTune

/-!
Claim B8.146. A product correction sets the target in a quotient.
Removing a prefix of groups with trivial image then reduces the
excess without losing that target.

Uncompiled draft. The existence of the correcting product and the
supply of groups are separate hypotheses.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem tune_coset {ι G Q : Type*} [CommGroup G] [CommGroup Q] (π : G →* Q)
    (E u z : G) (hu : π u = π z / π E) (w : ι → ℝ) (g : ι → G)
    (xs : List ι) {C A : ℝ} (ha : 0 ≤ A) (hc : 0 < C)
    (hb : ∀ i ∈ xs, w i ≤ C) (hg : ∀ i ∈ xs, π (g i) = 1)
    (ht : A ≤ (xs.map w).sum) :
    ∃ P R : List ι, xs = P ++ R ∧ π (E * u / (P.map g).prod) = π z ∧
      0 ≤ A - (P.map w).sum ∧ A - (P.map w).sum < C := by
  obtain ⟨P, R, h, he, h₀, h₁⟩ := tune_band w (π ∘ g) xs ha hc hb hg ht
  refine ⟨P, R, h, ?_, h₀, h₁⟩
  rw [map_div, map_mul, hu, mul_div_cancel, map_list_prod, List.map_map, he, div_one]

end Brocard.Draft.Support
