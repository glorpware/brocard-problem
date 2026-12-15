import Mathlib

/-!
Claim E3.129. For d a sum of two squares the tangent on
dU² = w² + c² admits a square product identity, and the
product at B congruent to -1 simplifies to d times a square.

Uncompiled draft. These identities are valid before division.
They do not establish local solubility or lift residue classes.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem negative_tangent {K : Type*} [CommRing K] (d s t w c U : K)
    (hd : d = s^2 + t^2) (hu : d*U^2 = w^2 + c^2) :
    (d*U-t*w-c*s)*(d*U+t*w+c*s) = (s*w-c*t)^2 ∧
      (t*w+c*s)*(t*w-c*s) = d*(t^2*U^2-c^2) := by
  constructor
  · calc
      _ = d*(d*U^2) - (t*w+c*s)^2 := by ring
      _ = _ := by rw [hu, hd]; ring
  · calc
      _ = t^2*((w^2+c^2)-c^2) - c^2*s^2 := by ring
      _ = _ := by rw [← hu, hd]; ring

theorem negative_residue {K : Type*} [CommRing K] (d s t w Y : K)
    (hd : d = s^2 + t^2) (hy : d*Y^2 = w^2 + 1) :
    (d*Y-t*w-s)*(d*Y-t*w+s) = d*(w-t*Y)^2 := by
  calc
    _ = d*(w-t*Y)^2 + (d-t^2)*(d*Y^2 - w^2) - s^2 := by ring
    _ = _ := by rw [hy, hd]; ring

end Brocard.Draft.Frey
