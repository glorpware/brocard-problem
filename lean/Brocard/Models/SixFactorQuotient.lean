import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Claim R4.25. The six-factor quotient satisfies the marked cubic equation
on the chart where the reciprocal coordinate is defined. -/

namespace Brocard.FactorialPell

/-- Pair the six linear factors about their midpoint. -/
theorem centered_six {K : Type*} [CommRing K] (x : K) :
    64 * ((x+1)*(x+2)*(x+3)*(x+4)*(x+5)*(x+6)) =
      ((2*x+7)^2-1)*((2*x+7)^2-9)*((2*x+7)^2-25) := by ring

/-- Multiplication by the centered coordinate gives the quartic quotient. -/
theorem quartic_quotient {K : Type*} [CommRing K] {z y : K}
    (h : y^2 = (z^2-1)*(z^2-9)*(z^2-25)) :
    (z*y)^2 = z^2*(z^2-1)*(z^2-9)*(z^2-25) := by
  rw [mul_pow, h]
  ring

/-- The six-factor quotient satisfies the marked cubic equation on the chart
where the reciprocal coordinate is defined. -/
theorem quotient_cubic {K : Type*} [Field K] {w v : K}
    (hw : w ≠ 0) (h : v^2 = w*(w-1)*(w-9)*(w-25)) :
    (225*v/w^2)^2 = (-225/w+225)*(-225/w+25)*(-225/w+9) := by
  field_simp
  ring_nf at h ⊢
  linear_combination 50625 * h

/-- Clearing the denominator in the tangent doubling formula gives the
numerator used for the valuation descent. -/
theorem doubling_numerator {K : Type*} [CommRing K] (a b c t : K) :
    (3*t^2 + 2*a*t + b)^2 - 4*(t^3 + a*t^2 + b*t + c)*(a + 2*t) =
      t^4 - 2*b*t^2 - 8*c*t + b^2 - 4*a*c := by ring

/-- The tangent and its reflected third intersection, using exact rationals. -/
theorem marked_double :
    (7875 / 450 : ℚ) = 35/2 ∧
    (35 / 2 : ℚ)^2 - 259 = 189/4 ∧
    (-225 : ℚ) - 35/2 * (189/4) = -8415/8 := by norm_num

end Brocard.FactorialPell
