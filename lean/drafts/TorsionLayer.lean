import Mathlib

/-!
Claim E3.127. Given the relations on the two primary groups,
the image under f of twice the four-torsion of A equals four
times the eight-torsion of B.

Uncompiled draft. This is the subgroup step for the next radical.
The isogenies, Kummer sequences and duality required to apply it
are inputs. Neither group needs to be finite.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem torsion_layer {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (f : A →+ B) (g : B →+ A) (hf : Function.Injective f)
    (hg : Function.Surjective g) (hfg : ∀ y, f (g y) = (2 : ℕ) • y) (z : B) :
    (∃ x : A, (4 : ℕ) • x = 0 ∧ f ((2 : ℕ) • x) = z) ↔
      ∃ y : B, (8 : ℕ) • y = 0 ∧ (4 : ℕ) • y = z := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    obtain ⟨y, rfl⟩ := hg x
    have h := congrArg f hx
    rw [map_nsmul, hfg, smul_smul, map_zero] at h
    exact ⟨y, h, by rw [map_nsmul, hfg, smul_smul] <;> rfl⟩
  · rintro ⟨y, hy, rfl⟩
    refine ⟨g y, hf ?_, ?_⟩
    · rw [map_nsmul, hfg, smul_smul, map_zero]
      exact hy
    · rw [map_nsmul, hfg, smul_smul] <;> rfl

end Brocard.Draft.Frey
