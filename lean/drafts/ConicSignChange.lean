import Mathlib

/-!
Claim E3.126. Flipping two signs in the halving formula changes
the coordinates by the rational formula for adding the remaining
point of order two.

Uncompiled draft. The abscissas below are measured from the
remaining root. The chord rule and the interpretation of this
translation on the geometric covering are external inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem conic_sign_change {K : Type*} [Field K] (z t u : K)
    (hne : (z + t) * (z + u) ≠ 0) :
    let A := (z^2 - t^2) * (z^2 - u^2)
    let X := (z+t)*(z+u)
    let Y := X*(t+u)
    let X' := (z-t)*(z-u)
    X' = A/X ∧ X'*(-t-u) = -(A*Y)/X^2 := by
  have ha : (z^2 - t^2) * (z^2 - u^2) =
      ((z-t)*(z-u)) * ((z+t)*(z+u)) := by ring
  dsimp only
  constructor
  · exact (eq_div_iff hne).mpr ha.symm
  · apply (eq_div_iff (pow_ne_zero 2 hne)).mpr
    rw [ha]
    ring

end Brocard.Draft.Frey
