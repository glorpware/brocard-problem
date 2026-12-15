import Mathlib

/-!
Claim E3.128. For a square upper neighbor the two tangent
lines have product F = (w - 1)(w - B). Either or both factors
can be replaced using the two covering equations.

Uncompiled draft. Cleared identities only. Local unit tests,
choice of nonzero denominators and evaluation of the Hilbert
symbols remain in the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem square_tangents {K : Type*} [CommRing K] (w B d X Y : K)
    (hX : w^2 - B^2 = d*X^2) (hY : w^2 - 1 = d*Y^2) :
    let F := (w-1)*(w-B)
    F*(w+1) = d*Y^2*(w-B) ∧ F*(w+B) = d*X^2*(w-1) ∧
      F*((w+1)*(w+B)) = (d*X*Y)^2 := by
  dsimp only
  constructor
  · rw [← hY]
    ring
  constructor
  · rw [← hX]
    ring
  · calc
      _ = (w^2-1)*(w^2-B^2) := by ring
      _ = _ := by rw [hY, hX]; ring

end Brocard.Draft.Frey
