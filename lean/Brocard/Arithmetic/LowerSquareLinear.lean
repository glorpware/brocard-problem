import Mathlib
import Brocard.Arithmetic.LowerSquareWindow

/-!
Claim A10.16: for n ≥ 32, if n! + 1 = m² and m = w² + s with s ≥ 2, then 2s > n + 2.
-/

namespace Brocard.LowerGap

/-- For all offsets at least two the strict linear bound has no analytic hypothesis. -/
theorem lower_square_linear {n m w s : ℕ} (hn : 32≤n) (hB : Brocard.IsSolution n m)
    (hroot : m=w^2+s) (hs : 2≤s) : n+2<2*s := by
  by_cases hu : s<n
  · obtain ⟨p,_,_,_,h,hh,_⟩ := lower_square_window hn hB hroot hs hu
    omega
  · omega

end Brocard.LowerGap
