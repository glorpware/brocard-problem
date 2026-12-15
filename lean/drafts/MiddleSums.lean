import Mathlib

/-!
Claim B8.110. Once the numerator and denominator sums give twice the
two factors, the middle digit is even and four times the product plus
one is a square.

Uncompiled draft. This is the integer end of the argument. For the
interval step with only the denominator sum see B8.112.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

/-- Consecutive columns have determinant of magnitude one. The two
sum identities give both parity and an explicit square root. -/
theorem square_of_sums {U V A a b z d : ℤ}
    (hdet : (a * d - b * z) ^ 2 = 1)
    (hU : 2 * U = a * (A * a + 2 * b))
    (hV : 2 * V = z * (A * z + 2 * d)) :
    Even A ∧ 4 * (U * V) + 1 = (a * (A * z + d) + b * z) ^ 2 := by
  constructor
  · let k := (U - a * b) * d ^ 2 + (V - z * d) * b ^ 2 - A * a * b * z * d
    refine ⟨k, ?_⟩
    calc
      A = A * (a * d - b * z) ^ 2 := by rw [hdet, mul_one]
      _ = (2 * U - 2 * a * b) * d ^ 2 + (2 * V - 2 * z * d) * b ^ 2 -
          2 * A * a * b * z * d := by rw [hU, hV]; ring
      _ = k + k := by dsimp [k]; ring
  · calc
      4 * (U * V) + 1 = (2 * U) * (2 * V) + (a * d - b * z) ^ 2 := by
        rw [hdet]
        ring
      _ = _ := by rw [hU, hV]; ring

end Brocard.Draft.Middle
