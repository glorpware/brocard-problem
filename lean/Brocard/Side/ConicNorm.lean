import Mathlib

/-!
Claim N3.3: the conic has a rational point iff F = X² + d·Y², where ab = d·u².
-/

namespace Brocard.NormRay

/-- The weighted conic has a rational point iff F is represented by X²+dY²,
    where ab = d u². Both maps are explicit rational linear transformations. -/
theorem conic_iff_quadratic_norm {a b d u F : ℚ} (hs : a+b ≠ 0) (hu : u ≠ 0)
    (hab : a*b = d*u^2) :
    (∃ x y : ℚ, b*x^2 + a*y^2 = (a+b)*F) ↔ (∃ X Y : ℚ, X^2+d*Y^2=F) := by
  constructor
  · rintro ⟨x,y,h⟩
    refine ⟨(b*x+a*y)/(a+b),u*(y-x)/(a+b),?_⟩
    field_simp
    linear_combination (a+b)*h - (y-x)^2*hab
  · rintro ⟨X,Y,h⟩
    refine ⟨X-a*Y/u,X+b*Y/u,?_⟩
    field_simp
    linear_combination (a+b)*u^2*h + (a+b)*Y^2*hab

end Brocard.NormRay
