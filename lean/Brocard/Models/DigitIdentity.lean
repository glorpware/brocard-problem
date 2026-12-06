import Mathlib

/-!
Claim R3.11: the quotient after adding the digit t.
-/

namespace Brocard.RootTransport

/-- Exact update before reduction. -/
theorem digit_identity {M x j : ℤ} (h : x*(x+1)=M*j) (t : ℤ) :
    (x+t*M)*(x+t*M+1) = M*(j+(2*x+1)*t+M*t^2) := by
  linear_combination h

end Brocard.RootTransport
