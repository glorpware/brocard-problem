import Mathlib

/-!
Claim E3.150. At two logarithmic cutoffs the exponent is half
the initial scale less a linear loss and a quadratic remainder.
A fixed margin in the total width absorbs the remainder.

Uncompiled draft. The rank lower bound itself remains an input.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

theorem two_cutoff_exponent {x y L u v h k ε : ℝ} (hden : 0 < x + y)
    (hx : x = L - u * h) (hy : y = L - v * h)
    (hh : 0 ≤ h) (hwidth : u + v ≤ 4 * k - ε)
    (hloss : (u - v) ^ 2 * h ^ 2 ≤ (ε * h / 2) * (x + y)) :
    L / 2 - k * h + ε * h / 8 ≤ x * y / (x + y) := by
  have hid : x * y / (x + y) =
      (x + y) / 4 - (x - y) ^ 2 / (4 * (x + y)) := by
    have hne := hden.ne'
    field_simp
    <;> ring
  have hquad : (x - y) ^ 2 / (4 * (x + y)) ≤ ε * h / 8 := by
    apply (div_le_iff₀ (show 0 < 4 * (x + y) by positivity)).mpr
    rw [show (x - y) ^ 2 = (u - v) ^ 2 * h ^ 2 by rw [hx, hy]; ring]
    linarith only [hloss]
  rw [hid]
  linarith only [hx, hy, mul_le_mul_of_nonneg_right hwidth hh, hquad]

end Brocard.Draft.CrossResidue
