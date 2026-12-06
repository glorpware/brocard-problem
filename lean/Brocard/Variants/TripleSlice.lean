import Mathlib

/-!
Claim H4.6: the indicator of three signs with exactly one minus, as a polynomial.
-/

namespace Brocard.Windows

/-- Indicator of the three sign vectors with exactly one minus. -/
theorem triple_slice (a b c : ℤ) (ha : a=1 ∨ a= -1) (hb : b=1 ∨ b= -1)
    (hc : c=1 ∨ c= -1) :
    8*(if a+b+c=1 then 1 else 0) = 3+a+b+c-a*b-a*c-b*c-3*a*b*c := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> decide

end Brocard.Windows
