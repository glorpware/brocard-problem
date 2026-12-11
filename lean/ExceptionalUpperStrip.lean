import Mathlib

namespace Brocard.ExceptionalUpperStrip

-- Algebra only; does not formalize reciprocity, ideal theory, or the gap theorem.
theorem companion_quotients (a b : ℤ) :
    (a*b-2)*(a*b) - (a*b-a)^2 = a*(2*a*b-a-2*b) ∧
    (a*b-2)*(a*b) - (a*b-2*a)^2 = 2*a*(2*a*b-2*a-b) := by
  constructor <;> ring

theorem gap_identity (M a t : ℤ) :
    2*M*a - (2*M*(a-t)-(a-t)^2-1) =
      a^2 + 2*(M-a)*t + t^2 + 1 := by
  ring

end Brocard.ExceptionalUpperStrip
