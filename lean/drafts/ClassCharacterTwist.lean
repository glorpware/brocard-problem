import Mathlib

/-!
Claim E7.60, group step. A surjective character that agrees on local
subgroups with a quadratic character still gives the full quotient after
cancelling that character, provided it is onto on the kernel of the sign.

Claim E7.61, cyclic quotient step. Its order divides the exponent of
the source. Claim E7.62, kernel step. A group element lies in the
kernel of the twist exactly when both characters agree on it.

Uncompiled draft. Local reduction (E7.59), disjointness of fields,
continuity and class field theory are inputs to the application. Here
S denotes the union of the subgroups one wants to kill in a finite image.
The quotient below is an abstract group quotient.
-/

set_option autoImplicit false

namespace Brocard.Draft.ClassTwist

variable {G H : Type*} [Group G] [CommGroup H]

/-- Equality of the two characters is exactly the kernel condition. -/
theorem mem_twist_ker (θ χ : G →* H) (hχ : ∀ g, χ g ^ 2 = 1) (g : G) :
    g ∈ (θ * χ).ker ↔ θ g = χ g := by
  have hs : χ g * χ g = 1 := by rw [← pow_two, hχ]
  change θ g * χ g = 1 ↔ θ g = χ g
  constructor
  · intro h
    exact mul_right_cancel (h.trans hs.symm)
  · intro h
    rw [h, hs]

/-- Kill inertia and the prescribed splitting groups without losing image. -/
theorem onto_quotient (θ χ : G →* H) (S : Set G)
    (hχ : ∀ g, χ g ^ 2 = 1) (hlocal : ∀ g ∈ S, θ g = χ g)
    (himage : ∀ y, ∃ g, θ g = y ∧ χ g = 1) :
    ∃ f : (G ⧸ Subgroup.normalClosure S) →* H, Function.Surjective f ∧
      ∀ g : G, f (QuotientGroup.mk g) = θ g * χ g := by
  have hker : Subgroup.normalClosure S ≤ (θ * χ).ker := by
    apply Subgroup.normalClosure_le_normal
    intro g hg
    exact (mem_twist_ker θ χ hχ g).mpr (hlocal g hg)
  have hsurj : Function.Surjective (θ * χ) := by
    intro y
    obtain ⟨g, hg, hg'⟩ := himage y
    exact ⟨g, by rw [MonoidHom.mul_apply, hg, hg', mul_one]⟩
  exact ⟨QuotientGroup.lift _ _ hker,
    QuotientGroup.lift_surjective_of_surjective _ _ hsurj hker, fun _ => rfl⟩

/-- In a cyclic quotient the whole target order divides the source exponent. -/
theorem forced_exponent [IsCyclic H] (f : G →* H) (hf : Function.Surjective f) :
    Nat.card H ∣ Monoid.exponent G := by
  rw [← IsCyclic.exponent_eq_card]
  exact MonoidHom.exponent_dvd hf

end Brocard.Draft.ClassTwist
