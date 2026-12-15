import Mathlib

/-!
Claim E3.137. If every element of the two-torsion of an
abelian group has a half, then any biadditive pairing
vanishes on the two-torsion.

Uncompiled draft. The Selmer calculation giving the
divisibility hypothesis is separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem zero_first_pairing {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (b : A →+ A →+ B)
    (h : ∀ x : A, (2 : ℕ) • x = 0 → ∃ z, (2 : ℕ) • z = x)
    (x y : A) (hx : (2 : ℕ) • x = 0) (hy : (2 : ℕ) • y = 0) :
    b x y = 0 := by
  obtain ⟨z, rfl⟩ := h x hx
  rw [map_nsmul]
  change (2 : ℕ) • b z y = 0
  rw [← map_nsmul, hy, map_zero]

end Brocard.Draft.Frey
