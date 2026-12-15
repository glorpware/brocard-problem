import Mathlib

/-!
Claim E3.80. An invertible regular minor and an even exceptional
principal block contribute their dimensions additively to the pairing.

Uncompiled draft. The statement proves triviality of the kernel of the
selected principal matrix. The finite index set may be empty.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

variable {ι : Type*} [Fintype ι]

/-- The diagonal of the exceptional block is zero and all other entries are one. -/
private theorem exceptional_kernel (he : Even (Fintype.card ι)) (z : ι → ZMod 2)
    (hz : ∀ i, (∑ j, z j) - z i = 0) : z = 0 := by
  let S := ∑ j, z j
  have hc : ∀ i, z i = S := fun i => (sub_eq_zero.mp (hz i)).symm
  have hn : (Fintype.card ι : ZMod 2) = 0 := by
    obtain ⟨k, hk⟩ := he
    rw [← two_mul] at hk
    rw [hk, Nat.cast_mul, Nat.cast_ofNat, show (2 : ZMod 2) = 0 by decide, zero_mul]
  have hS : S = 0 := calc
    S = ∑ _j : ι, S := Finset.sum_congr rfl fun j _ => hc j
    _ = 0 := by rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, hn, zero_mul]
  exact funext fun i => (hc i).trans hS

/-- Solve the second, third and first equations in that order. -/
theorem combined_minor {U B : Type*} [AddCommGroup U] [AddCommGroup B]
    [Module (ZMod 2) U] [Module (ZMod 2) B]
    (J : B ≃ₗ[ZMod 2] U) (Jt : U ≃ₗ[ZMod 2] B)
    (X : (ι → ZMod 2) →ₗ[ZMod 2] U) (Xt : U →ₗ[ZMod 2] (ι → ZMod 2))
    (he : Even (Fintype.card ι)) (u : U) (b : B) (z : ι → ZMod 2)
    (h₁ : J b + X z = 0) (h₂ : Jt u = 0)
    (h₃ : ∀ i, Xt u i + ((∑ j, z j) - z i) = 0) :
    u = 0 ∧ b = 0 ∧ z = 0 := by
  have hu : u = 0 := Jt.injective (h₂.trans (map_zero Jt).symm)
  have hz : z = 0 := exceptional_kernel he z (by simpa [hu] using h₃)
  have hb : J b = 0 := by simpa [hz] using h₁
  exact ⟨hu, J.injective (hb.trans (map_zero J).symm), hz⟩

end Brocard.Draft.CrossResidue
