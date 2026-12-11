import Mathlib

/-! E7 continuation. Standalone auxiliary draft, NOT built.
Only polynomial identities and divisibility in the sextic proof;
no field, ramification or class group theorem is formalized here. -/

namespace Brocard.PureCubic

theorem signed_cubic_product (a b c x : ℤ) :
    (x^3 + a*x^2 + b*x + c) * (x^3 - a*x^2 + b*x - c) =
      x^6 + (2*b-a^2)*x^4 + (b^2-2*a*c)*x^2-c^2 := by
  ring

theorem coefficient_divisor (a b c : ℤ)
    (h1 : 2*b-a^2 = -3) (h2 : b^2-2*a*c = 3) : a ∣ (3 : ℤ) := by
  refine ⟨a^3 - 6*a - 8*c, ?_⟩
  linear_combination (2*b+a^2-3)*h1 - 4*h2

theorem resolvent_radical (t : ℚ) :
    t^3 + 4 - 3*t^2 = (t+1)*(t-2)^2 := by
  ring

end Brocard.PureCubic
