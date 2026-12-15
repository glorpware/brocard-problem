import Mathlib

/-!
Claim E3.99. When a symmetric binary form is not alternating,
its diagonal functional cuts out a hyperplane containing the
radical. Restricting to it loses either one or two in rank.

Uncompiled draft. The earlier flip step is independent of this
bound. This file treats the restriction in terms of a linear map.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

variable {V : Type*} [AddCommGroup V] [Module (ZMod 2) V]

/-- In the binary field the diagonal of a symmetric form is linear. -/
def diagonalBit (B : BilinForm (ZMod 2) V) (hs : B.IsSymm) : Module.Dual (ZMod 2) V where
  toFun x := B x x
  map_add' x y := by
    have h : ∀ a : ZMod 2, a + a = 0 := by decide
    simp only [map_add, add_apply, hs.eq y x]
    rw [add_assoc, ← add_assoc (B x y), h, zero_add]
  map_smul' c x := by
    rcases (show ∀ a : ZMod 2, a = 0 ∨ a = 1 by decide) c with rfl | rfl <;> simp

theorem map_radical {K W : Type*} [Field K] [AddCommGroup W] [Module K W]
    (B : BilinForm K W) (hr : B.IsRefl) (U : Submodule K W) :
    (ker (B.restrict U)).map U.subtype = U ⊓ B.orthogonal U := by
  refine le_antisymm ?_ (BilinForm.inf_orthogonal_self_le_ker_restrict hr)
  rintro _ ⟨x, hx, rfl⟩
  refine ⟨x.property, fun y hy => hr _ _ ?_⟩
  exact LinearMap.congr_fun (mem_ker.mp hx) (⟨y, hy⟩ : U)

theorem diagonal_restriction [FiniteDimensional (ZMod 2) V]
    (B : BilinForm (ZMod 2) V) (hs : B.IsSymm) (hna : ¬B.IsAlt) :
    let U := ker (diagonalBit B hs)
    (B.restrict U).IsAlt ∧
      (finrank (ZMod 2) (LinearMap.range B) =
        finrank (ZMod 2) (LinearMap.range (B.restrict U)) + 1 ∨
       finrank (ZMod 2) (LinearMap.range B) =
        finrank (ZMod 2) (LinearMap.range (B.restrict U)) + 2) := by
  let U := ker (diagonalBit B hs)
  have hne : diagonalBit B hs ≠ 0 := by
    intro hz
    apply hna
    exact fun x => LinearMap.congr_fun hz x
  have hu : ker B ≤ U := by
    intro x hx
    exact mem_ker.mpr (LinearMap.congr_fun (mem_ker.mp hx) x)
  have hcod : finrank (ZMod 2) U + 1 = finrank (ZMod 2) V :=
    Module.Dual.finrank_ker_add_one_of_ne_zero hne
  have ho := BilinForm.finrank_add_finrank_orthogonal hs.isRefl U
  rw [BilinForm.orthogonal_top_eq_ker hs.isRefl, inf_eq_right.mpr hu] at ho
  have hk : ker B ≤ B.orthogonal U := by
    rw [← BilinForm.orthogonal_top_eq_ker hs.isRefl]
    exact BilinForm.orthogonal_le le_top
  have h₁ := Submodule.finrank_mono (le_inf hu hk)
  have h₂ : finrank (ZMod 2) (U ⊓ B.orthogonal U : Submodule (ZMod 2) V) ≤
      finrank (ZMod 2) (B.orthogonal U) := Submodule.finrank_mono inf_le_right
  rw [← map_radical B hs.isRefl U, Submodule.finrank_map_subtype_eq] at h₁ h₂
  have h₃ := B.finrank_range_add_finrank_ker
  have h₄ := (B.restrict U).finrank_range_add_finrank_ker
  refine ⟨fun x => mem_ker.mp x.property, ?_⟩
  omega

end Brocard.Draft.Frey
