import Mathlib

/-!
Claim H1.9: −119 is a square modulo 10!, but 10! − 119 is not a square.
-/

namespace Brocard.SharpBoundary

/-- A negative nonsquare offset passes all congruence tests at 10! at equality. -/
theorem ten_local_endpoint : ((130109 : ℤ)^2 + 119) % (10 : ℕ).factorial = 0 := by decide

/-- The same local endpoint is absent at the actual first multiple of 10!. -/
theorem ten_actual_bracket : 1904^2 < (10 : ℕ).factorial-119 ∧
    (10 : ℕ).factorial-119 < 1905^2 := by decide

end Brocard.SharpBoundary
