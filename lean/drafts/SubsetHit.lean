import drafts.SubsetCharacters

/-!
Claim I4.36. If the sum of the nonprincipal errors plus the group
order is strictly smaller than the number of subsets, some nonempty
subset has the prescribed product, even for the identity.

Uncompiled draft. The generating sets and character bounds in the text
provide the strict inequality.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset

variable {G ι : Type*} [CommGroup G] [Fintype G] [DecidableEq G]
  [Fintype (G →* ℂˣ)] [DecidableEq (G →* ℂˣ)]
  [HasEnoughRootsOfUnity ℂ (Monoid.exponent G)]

theorem subset_hit (s : Finset ι) (b : ι → G) (z : G)
    (h : (Fintype.card G : ℝ) + (∑ χ ∈ (univ : Finset (G →* ℂˣ)).erase 1,
      ‖(χ (z⁻¹) : ℂ) * ∏ i ∈ s, (1 + (χ (b i) : ℂ))‖) < 2 ^ s.card) :
    ∃ t ⊆ s, t.Nonempty ∧ (∏ i ∈ t, b i) = z := by
  classical
  let F := fun χ : G →* ℂˣ => (χ (z⁻¹) : ℂ) * ∏ i ∈ s, (1 + (χ (b i) : ℂ))
  let T := s.powerset.filter fun t => z = ∏ i ∈ t, b i
  let S := (univ : Finset (G →* ℂˣ)).erase 1
  have he : (∑ χ ∈ S, F χ) + F 1 = (T.card : ℂ) * Fintype.card G :=
    (sum_erase_add univ F (mem_univ 1)).trans (subset_formula s b z)
  have hp : ‖F 1‖ = (2 : ℝ) ^ s.card := by
    have hf : F 1 = (2 : ℂ) ^ s.card := by simp [F, one_add_one_eq_two]
    rw [hf, norm_pow, Complex.norm_two]
  have ht : 1 < T.card := by
    have hv := norm_sub_le ((T.card : ℂ) * Fintype.card G) (∑ χ ∈ S, F χ)
    have hsub : (T.card : ℂ) * Fintype.card G - (∑ χ ∈ S, F χ) = F 1 := by
      rw [← he, add_sub_cancel_left]
    rw [hsub, hp, norm_mul, Complex.norm_natCast, Complex.norm_natCast] at hv
    by_contra! hle
    have hm : (T.card : ℝ) * Fintype.card G ≤ Fintype.card G :=
      mul_le_of_le_one_left (by positivity) (by exact_mod_cast hle)
    exact h.not_ge (hv.trans (add_le_add hm (norm_sum_le S F)))
  obtain ⟨t, ht, u, hu, hne⟩ := one_lt_card.mp ht
  have good : ∀ v ∈ T, v ⊆ s ∧ (∏ i ∈ v, b i) = z := by
    intro v hv
    obtain ⟨hs, hz⟩ := mem_filter.mp hv
    exact ⟨mem_powerset.mp hs, hz.symm⟩
  by_cases h₀ : t = ∅
  · have hu' : u ≠ ∅ := fun heq => hne (h₀.trans heq.symm)
    exact ⟨u, (good u hu).1, nonempty_iff_ne_empty.mpr hu', (good u hu).2⟩
  exact ⟨t, (good t ht).1, nonempty_iff_ne_empty.mpr h₀, (good t ht).2⟩

end Brocard.Draft.Split
