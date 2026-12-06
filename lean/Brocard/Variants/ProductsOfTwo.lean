import Mathlib

/-!
Claim H3.1: a(a + 1) + 1 lies strictly between a² and (a + 1)².
-/

namespace Brocard.Windows

theorem two_bracket (a : ℕ) (ha : 0 < a) :
    a^2 < a.ascFactorial 2 + 1 ∧ a.ascFactorial 2 + 1 < (a+1)^2 := by
  simp [Nat.ascFactorial]
  constructor <;> nlinarith

end Brocard.Windows
