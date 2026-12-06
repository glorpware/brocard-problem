import Mathlib

/-!
Claim R1.6: the values a² + 2am + 1 have second difference 2.
-/

namespace Brocard.Quartet

theorem probe_second_difference (a m : ℤ) :
    ((a+2)^2 + 2*(a+2)*m + 1) - 2*((a+1)^2 + 2*(a+1)*m + 1)
       + (a^2 + 2*a*m + 1) = 2 := by ring

end Brocard.Quartet
