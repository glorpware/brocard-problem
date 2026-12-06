import Mathlib

/-!
Claim H3.2: a(a+1)(a+2)(a+3) + 1 = (a² + 3a + 1)².
-/

namespace Brocard.Windows

theorem four_identity (a : ℕ) :
    a.ascFactorial 4 + 1 = (a^2+3*a+1)^2 := by
  simp [Nat.ascFactorial]
  ring

end Brocard.Windows
