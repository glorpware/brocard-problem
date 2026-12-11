import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring

/-! Claim R4.24. At a fixed factorial split, the Brown equation is exactly the
Pell equation with its prescribed second coordinate. -/

namespace Brocard.FactorialPell

/-- At a fixed factorial split, the Brown equation is exactly the Pell equation
with its prescribed second coordinate. -/
theorem factorial_fiber (x h d s m : ℕ) (hs : x.factorial = d * s ^ 2) :
    m ^ 2 = (x + h).factorial + 1 ↔
      m ^ 2 = d * (x + 1).ascFactorial h * s ^ 2 + 1 := by
  rw [← Nat.factorial_mul_ascFactorial, hs]
  ring_nf

end Brocard.FactorialPell
