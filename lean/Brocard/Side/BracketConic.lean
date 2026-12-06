import Mathlib
import Brocard.Side.WeightedIdentity

/-!
Claim N3.2: for rationals with a ≠ 0, the points (x, y) on b·x² + a·y² = (a+b)·F are
exactly those with x² = F − a·t and y² = F + b·t for some rational t, of any sign.
-/

namespace Brocard.NormRay

/-- Any rational point on the weighted conic reconstructs a common shift. -/
theorem bracket_iff_conic {a b F x y : ℚ} (ha : a ≠ 0) :
    (∃ t : ℚ, x^2 = F-a*t ∧ y^2 = F+b*t) ↔ b*x^2+a*y^2=(a+b)*F := by
  constructor
  · rintro ⟨t,hx,hy⟩
    exact weighted_identity hx hy
  · intro h
    refine ⟨(F-x^2)/a, ?_, ?_⟩
    · field_simp
      ring
    · field_simp
      linarith

end Brocard.NormRay
