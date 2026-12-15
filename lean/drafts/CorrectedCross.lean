import Mathlib

/-!
Claim E3.130. For a map of rows into the product of a test space
R and the dual of the column space Q, the cross rank after
correction loses at most the dimension of R. Correctable
columns are those with test values in the image of the row test.

Uncompiled draft. This is the simultaneous rank estimate before
the h further conditions. The arithmetic realization and lifting
of the two pairing blocks are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

variable {K P Q R : Type*} [Field K]
    [AddCommGroup P] [Module K P] [FiniteDimensional K P]
    [AddCommGroup Q] [Module K Q] [FiniteDimensional K Q]
    [AddCommGroup R] [Module K R] [FiniteDimensional K R]

private lemma image_loss (f : P →ₗ[K] Q) (g : Q →ₗ[K] R) :
    finrank K (LinearMap.range f) ≤
      finrank K (LinearMap.range (g.comp f)) + finrank K (ker g) := by
  let W := LinearMap.range f
  have h := (g.domRestrict W).finrank_range_add_finrank_ker
  rw [range_domRestrict, ← Submodule.finrank_map_subtype_eq W (ker (g.domRestrict W)),
    domRestrict, ker_comp, Submodule.map_comap_subtype] at h
  have he : LinearMap.range (g.comp f) = W.map g := range_comp f g
  rw [he]
  have hi := Submodule.finrank_mono (show W ⊓ ker g ≤ ker g from inf_le_right)
  change finrank K W ≤ _
  omega

theorem corrected_cross (f : P →ₗ[K] R) (g : Q →ₗ[K] R) (m : P →ₗ[K] Module.Dual K Q) :
    let W := ker ((LinearMap.range f).mkQ.comp g)
    finrank K (LinearMap.range (f.prod m)) ≤
      finrank K (LinearMap.range (W.dualRestrict.comp (m.domRestrict (ker f)))) +
        finrank K R := by
  let h := (LinearMap.range f).mkQ.comp g
  let W := ker h
  let b := m.domRestrict (ker f)
  have hf := f.finrank_range_add_finrank_ker
  have hp := (f.prod m).finrank_range_add_finrank_ker
  have hb := (m.domRestrict (ker f)).finrank_range_add_finrank_ker
  rw [ker_prod] at hp
  rw [← Submodule.finrank_map_subtype_eq (ker f) (ker (m.domRestrict (ker f))),
    domRestrict, ker_comp, Submodule.map_comap_subtype] at hb
  have hb' : finrank K (LinearMap.range b) + finrank K (ker f ⊓ ker m) =
      finrank K (ker f) := hb
  have hh : finrank K (LinearMap.range h) + finrank K W = finrank K Q :=
    h.finrank_range_add_finrank_ker
  have hq := (LinearMap.range f).finrank_quotient_add_finrank
  have hl := (LinearMap.range h).finrank_le
  have hd := Subspace.finrank_add_finrank_dualAnnihilator_eq W
  have hr := image_loss b W.dualRestrict
  rw [Submodule.dualRestrict_ker_eq_dualAnnihilator] at hr
  change finrank K (LinearMap.range (f.prod m)) ≤
    finrank K (LinearMap.range (W.dualRestrict.comp b)) + finrank K R
  omega

end Brocard.Draft.Frey
