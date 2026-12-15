import Mathlib

/-!
Claim E3.79, splitting step. If restriction of a pairing to a subgroup
identifies it with its dual, each ambient element differs from a unique
subgroup element by a vector orthogonal to that subgroup.

Uncompiled draft. G need not be finite. V is the selected subspace,
D its dual, i the map to G and f the map given by pairing with V.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

/-- A perfect restriction gives injectivity and unique orthogonal decomposition. -/
theorem split_off {V G D : Type*} [AddCommGroup V] [AddCommGroup G] [AddCommGroup D]
    (i : V →+ G) (f : G →+ D) (h : Function.Bijective (f.comp i)) :
    Function.Injective i ∧ ∀ g : G, ∃! v : V, g - i v ∈ f.ker := by
  constructor
  · intro v w he
    exact h.1 (congrArg f he)
  · intro g
    obtain ⟨v, hv⟩ := h.2 (f g)
    change f (i v) = f g at hv
    refine ⟨v, ?_, ?_⟩
    · change f (g - i v) = 0
      rw [map_sub, hv, sub_self]
    · intro w hw
      change f (g - i w) = 0 at hw
      rw [map_sub, sub_eq_zero] at hw
      exact h.1 (hw.symm.trans hv.symm)

end Brocard.Draft.CrossResidue
