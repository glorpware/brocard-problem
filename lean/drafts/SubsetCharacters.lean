import Mathlib

/-!
Claim I4.36. The number of subsets giving a prescribed product,
multiplied by the group order, is the sum of the corresponding
products of character factors.

Uncompiled draft. Work in a finite abelian group. The character type
is finite by Mathlib's duality equivalence. A choice of enumeration
and enough roots of unity are explicit typeclass inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset

variable {G : Type*} [CommGroup G] [Fintype G] [DecidableEq G]
  [Fintype (G →* ℂˣ)] [HasEnoughRootsOfUnity ℂ (Monoid.exponent G)]

theorem character_sum (g : G) :
    ∑ χ : G →* ℂˣ, (χ g : ℂ) = if g = 1 then (Fintype.card G : ℂ) else 0 := by
  by_cases h : g = 1
  · have hc : Fintype.card (G →* ℂˣ) = Fintype.card G :=
      Fintype.card_congr
        (CommGroup.monoidHom_mulEquiv_of_hasEnoughRootsOfUnity G ℂ).some.toEquiv
    simp [h, hc]
  rw [if_neg h]
  obtain ⟨χ, hχ⟩ := CommGroup.exists_apply_ne_one_of_hasEnoughRootsOfUnity G ℂ h
  have hn : (χ g : ℂ) ≠ 1 := fun he => hχ (Units.ext he)
  refine eq_zero_of_mul_eq_self_left hn ?_
  rw [mul_sum]
  exact Fintype.sum_bijective _ (Group.mulLeft_bijective χ) _ _ fun _ => rfl

theorem subset_formula {ι : Type*} (s : Finset ι) (b : ι → G) (z : G) :
    (∑ χ : G →* ℂˣ, (χ (z⁻¹) : ℂ) * ∏ i ∈ s, (1 + (χ (b i) : ℂ))) =
      (((s.powerset.filter fun t => z = ∏ i ∈ t, b i).card : ℂ) * Fintype.card G) := by
  have he : ∀ (χ : G →* ℂˣ) (t : Finset ι),
      (χ (z⁻¹) : ℂ) * (∏ i ∈ t, (χ (b i) : ℂ)) = (χ (z⁻¹ * ∏ i ∈ t, b i) : ℂ) := by
    intro χ t
    let f := (Units.coeHom ℂ).comp χ
    change f (z⁻¹) * ∏ i ∈ t, f (b i) = f (z⁻¹ * ∏ i ∈ t, b i)
    rw [map_mul, map_prod]
  simp_rw [prod_one_add, mul_sum, he]
  rw [sum_comm]
  simp_rw [character_sum, inv_mul_eq_one]
  rw [← sum_filter, sum_const, nsmul_eq_mul]

end Brocard.Draft.Split
