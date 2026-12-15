import drafts.SupportBalance

/-!
Claim B8.147. When the starting and target residues have the same
image, the exact multiplier needed lies in the retained subgroup.
A move attaining it and the open interval gives both the target
and a gap strictly greater than one.

Uncompiled draft. This uses the map to the quotient by the retained
subgroup. The joint existence and count of moves are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

variable {G Q : Type*} [CommGroup G] [CommGroup Q]

theorem finish_target {Ω : Type*} (π : G →* Q) (E₀ z : G) (he : π E₀ = π z)
    {h r : ℝ} (g : Ω → G) (S D E : Ω → ℝ)
    (hit : ∀ v ∈ π.ker, ∃ x, g x = v ∧ h - r < S x ∧ S x < 2 * h - r)
    (actual : ∀ x, Real.log (E x / D x) = r + S x)
    (pos : ∀ x, 0 < D x ∧ 0 < E x)
    (large : ∀ x, h < r + S x → r + S x < 2 * h → 1 ≤ D x * h) :
    ∃ x, E₀ * g x = z ∧ h < Real.log (E x / D x) ∧
      Real.log (E x / D x) < 2 * h ∧ 1 < E x - D x := by
  have hg : z / E₀ ∈ π.ker := MonoidHom.mem_ker.mpr (by rw [map_div, he, div_self'])
  obtain ⟨x, hx, hl, hu⟩ := hit _ hg
  have ha : h < r + S x := by linarith only [hl]
  have hb : r + S x < 2 * h := by linarith only [hu]
  refine ⟨x, by rw [hx, mul_div_cancel], ?_⟩
  rw [actual x]
  exact ⟨ha, hb, gap_from_log (pos x).1 (pos x).2 (large x ha hb) (by rwa [actual x])⟩

end Brocard.Draft.Support
