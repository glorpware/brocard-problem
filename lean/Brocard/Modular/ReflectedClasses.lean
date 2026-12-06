import Mathlib

/-!
Claim B7.4: with i² = −1: if 4F = 3i then 8(F + 1) = (3 + i)², and if 15G = −8i then
15(G + 1) = (4 − i)².
-/

namespace Brocard.HalfWilson

/-- Both remaining square-class identities, with cleared denominators. -/
theorem reflected_square_classes {K : Type*} [CommRing K] {i F G : K}
    (hi : i^2= -1) (hF : 4*F=3*i) (hG : 15*G= -8*i) :
    8*(F+1)=(3+i)^2 ∧ 15*(G+1)=(4-i)^2 := by
  constructor
  · linear_combination 2*hF - hi
  · linear_combination hG - hi

end Brocard.HalfWilson
