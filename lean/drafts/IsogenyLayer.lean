import Mathlib

/-!
Claims E3.143 and E3.146. If an injection f composed
with a surjection g is multiplication by n, the elements
f(r x) with x killed by 2r are exactly the rn y with y
killed by 2rn.

Uncompiled draft. This includes n = 4 and r = 2 for the
image of the radical on Q, and n = 2 and r = 1 for J.
No finiteness is assumed.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem isogeny_layer {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (n r : ℕ) (f : A →+ B) (g : B →+ A) (hf : Function.Injective f)
    (hg : Function.Surjective g) (comp : ∀ y, f (g y) = n • y) (z : B) :
    (∃ x : A, (2*r) • x = 0 ∧ f (r • x) = z) ↔
      ∃ y : B, (2*r*n) • y = 0 ∧ (r*n) • y = z := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    obtain ⟨y, rfl⟩ := hg x
    have h := congrArg f hx
    rw [map_nsmul, comp, smul_smul, map_zero] at h
    exact ⟨y, h, by rw [map_nsmul, comp, smul_smul]⟩
  · rintro ⟨y, hy, rfl⟩
    refine ⟨g y, hf ?_, ?_⟩
    · rw [map_nsmul, comp, smul_smul, map_zero]
      exact hy
    · rw [map_nsmul, comp, smul_smul]

end Brocard.Draft.Frey
