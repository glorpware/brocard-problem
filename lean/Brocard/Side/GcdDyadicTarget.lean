import Mathlib

/-! Claim N4.24.
# Scalar target bound for the dyadic gcd-window certificate (draft)

Auxiliary inequality only. The full prime-block reduction and finite
certificate computations are not formalized by this source.
-/

namespace Brocard.GcdDyadic

theorem target_le_square (d a h : ℕ) (hd : 1 ≤ d) (hh : h ≤ a) :
    d * h ^ 2 ≤ (d * a) ^ 2 := by
  have hs : h * h ≤ a * a := Nat.mul_le_mul hh hh
  have hd2 : d ≤ d * d := by
    simpa using Nat.mul_le_mul_left d hd
  calc
    d * h ^ 2 ≤ d * a ^ 2 := by
      simpa only [pow_two] using Nat.mul_le_mul_left d hs
    _ ≤ d ^ 2 * a ^ 2 := by
      simpa only [pow_two] using Nat.mul_le_mul_right (a * a) hd2
    _ = (d * a) ^ 2 := by ring

end Brocard.GcdDyadic
