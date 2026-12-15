import Mathlib

/-!
Claim E3.126. If x minus the three roots is z², t² and u²,
the three pair sums give coordinates whose tangent of slope
z + t + u doubles back to (x, ztu).

Uncompiled draft. These are polynomial identities and the
Mathlib affine addition formulas at the indicated slope.
The geometric interpretation assumes a smooth cubic, distinct
roots and a generic point. No statement on divisor classes.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open WeierstrassCurve

theorem conic_halving {K : Type*} [Field K] (W : Affine K)
    (x z t u : K) (h₁ : W.a₁ = 0) (h₃ : W.a₃ = 0)
    (h₂ : W.a₂ = -((x - z^2) + (x - t^2) + (x - u^2))) :
    let s := z + t + u
    let ξ := x + (z*t + z*u + t*u)
    let η := (z+t) * (z+u) * (t+u)
    let A := ξ - (x - z^2)
    let B := ξ - (x - t^2)
    let C := ξ - (x - u^2)
    η^2 = A*B*C ∧ A*B + A*C + B*C = 2*s*η ∧
      W.addX ξ ξ s = x ∧ W.addY ξ ξ η s = z*t*u := by
  simp only [Affine.addX, Affine.addY, Affine.negAddY, Affine.negY, h₁, h₂, h₃]
  exact ⟨by ring, by ring, by ring, by ring⟩

end Brocard.Draft.Frey
