import Mathlib

/-!
Claim J5.6: 10! + 36⁴ = 48⁴ and gcd(36, 48) = 12.
-/

namespace Brocard.EqualPowers

/-- Barfield's nonprimitive quartic counterexample. -/
theorem barfield_example : (10 : ℕ).factorial + 36^4 = 48^4 ∧ Nat.gcd 36 48 = 12 := by
  decide

end Brocard.EqualPowers
