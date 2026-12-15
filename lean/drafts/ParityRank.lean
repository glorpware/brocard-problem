import Mathlib

/-!
Claim E3.96. A single parity condition costs at most one in
the rank of the cross rectangle.

Uncompiled draft. The linear map f returns the list of regular
pairings. Restricting the input to the kernel of c imposes the
parity condition. The argument works over any field.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Module

/-- The kernel after restricting the domain embeds in the original kernel. -/
theorem rank_cost {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] (f : V →ₗ[K] W) (c : V →ₗ[K] K) :
    finrank K (LinearMap.range f) ≤
      finrank K (LinearMap.range (f.domRestrict (LinearMap.ker c))) + 1 := by
  let g := f.domRestrict (LinearMap.ker c)
  let i : LinearMap.ker g →ₗ[K] LinearMap.ker f :=
    { toFun := fun x => ⟨x.val.val, x.property⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hi : Function.Injective i := by
    intro x y h
    exact Subtype.ext (Subtype.ext (congrArg Subtype.val h))
  have hk : finrank K (LinearMap.ker g) ≤ finrank K (LinearMap.ker f) :=
    LinearMap.finrank_le_finrank_of_injective hi
  have hc : finrank K (LinearMap.range c) ≤ 1 := by
    simpa only [Module.finrank_self] using (LinearMap.range c).finrank_le
  change finrank K (LinearMap.range f) ≤ finrank K (LinearMap.range g) + 1
  have hf := f.finrank_range_add_finrank_ker
  have hg := g.finrank_range_add_finrank_ker
  have ht := c.finrank_range_add_finrank_ker
  omega

end Brocard.Draft.CrossResidue
