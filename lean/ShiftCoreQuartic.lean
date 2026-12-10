/- R1.31–R1.32 draft algebraic helpers. Not built or axiom-audited.
The complete character-core, asymptotic and quartic equivalence
statements are not formalized by these identities. -/
import Mathlib

namespace Brocard.ShiftCore

theorem difference_sum_identity (a b : ℤ) :
    (a + b)^2 - (a - b)^2 = 4 * a * b := by
  ring

theorem paired_quartic (t a : ℤ) :
    t * (t + 1) * (t + a) * (t + a + 1) =
      (t * (t + a + 1)) * (t * (t + a + 1) + a) := by
  ring

theorem parameter_square (t a : ℤ) :
    (2*t + a + 1)^2 = (a + 1)^2 + 4*t*(t + a + 1) := by
  ring

theorem scaled_root (t a : ℤ) :
    (a + 2*t*(t+a+1))^2 - a^2 =
      4*t*(t+1)*(t+a)*(t+a+1) := by
  ring

end Brocard.ShiftCore
