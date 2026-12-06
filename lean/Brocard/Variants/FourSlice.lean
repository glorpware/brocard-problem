import Mathlib

/-!
Claim H4.7: the indicator of four signs summing to zero, as a polynomial.
-/

namespace Brocard.Windows

/-- The central slice on four signs has no odd-degree Fourier terms. -/
theorem four_slice (a b c d : ℤ) (ha : a=1 ∨ a= -1) (hb : b=1 ∨ b= -1)
    (hc : c=1 ∨ c= -1) (hd : d=1 ∨ d= -1) :
    8*(if a+b+c+d=0 then 1 else 0) =
      3-(a*b+a*c+a*d+b*c+b*d+c*d)+3*a*b*c*d := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> rcases hd with rfl | rfl <;> decide

end Brocard.Windows
