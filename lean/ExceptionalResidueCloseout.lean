import Mathlib

namespace Brocard.ExceptionalResidueCloseout

-- Algebra only; no local-global or prime-symbol assertion.
theorem reciprocal_relation {R : Type*} [CommRing R] (p t u : R)
    (hu : t * u = 1) (hp : 2 * (p + 1) = -(t + u)) :
    2 * t * (-p) = (t + 1)^2 := by
  calc
    2 * t * (-p) = 2 * t - t * (2 * (p + 1)) := by ring
    _ = t^2 + 2 * t + t * u := by rw [hp]; ring
    _ = (t + 1)^2 := by rw [hu]; ring

end Brocard.ExceptionalResidueCloseout
