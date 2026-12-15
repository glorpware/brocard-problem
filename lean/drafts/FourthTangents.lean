import Mathlib

/-!
Claim E3.148. The three rational points on the projected
conics at W = 1 give precisely the stated primitive polar
lines after division by 272, 325 and 567.

Uncompiled draft. The equations and polar forms are checked
over the integers. The interpretation as tangent functions
on the two-covering is a written input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem fourth_tangents (X Y Z W : ℤ) :
    (85:ℤ)*208^2 - 51*176^2 = 4225^2 - 3969^2 ∧
    (85:ℤ)*520^2 - 15*585^2 = 4225^2 ∧
    (51:ℤ)*756^2 - 15*945^2 = 3969^2 ∧
    85*208*Z - 51*176*Y - (4225^2-3969^2)*W =
      272*(65*Z - 33*Y - 7712*W) ∧
    85*520*Z - 15*585*X - 4225^2*W =
      325*(136*Z - 27*X - 54925*W) ∧
    51*756*Y - 15*945*X - 3969^2*W =
      567*(68*Y - 25*X - 27783*W) := by
  refine ⟨by norm_num, by norm_num, by norm_num, ?_, ?_, ?_⟩ <;> ring

end Brocard.Draft.Frey
