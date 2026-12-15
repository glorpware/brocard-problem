import Mathlib

/-!
Claim E3.105. An isotropic subspace of dimension d in a
v-dimensional alternating space forces the radical to have
dimension at least 2d - v.

Uncompiled draft. This includes degenerate forms. The isotropic
spaces from each descent and the rational torsion classes are
external to this dimension argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

theorem isotropic_radical {K V : Type*} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (B : BilinForm K V) (hb : B.IsAlt) (W : Submodule K V)
    (hw : ∀ x ∈ W, ∀ y ∈ W, B x y = 0) :
    2 * finrank K W ≤ finrank K V + finrank K (ker B) := by
  have hi : W ≤ B.orthogonal W := fun y hy x hx => hw x hx y hy
  have h := BilinForm.finrank_add_finrank_orthogonal hb.isRefl W
  rw [BilinForm.orthogonal_top_eq_ker hb.isRefl] at h
  have h₁ := Submodule.finrank_mono hi
  have h₂ : finrank K (W ⊓ ker B : Submodule K V) ≤ finrank K (ker B) :=
    Submodule.finrank_mono inf_le_right
  omega

end Brocard.Draft.Frey
