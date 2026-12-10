import Mathlib

/-! Draft auxiliary lemmas for V-deepening. Not compiled in this continuation.
    Not a formalization of the analytic or conditional claims. -/

namespace Brocard.VDeepDraft

theorem square_shift_factorization (m a : ℤ) :
    m ^ 2 - a ^ 2 = (m - a) * (m + a) := by
  ring

theorem cubic_linear_factor (x y : ℤ) :
    4 * (x ^ 2 - x * y + y ^ 2) =
      (x + y) ^ 2 + 3 * (x - y) ^ 2 := by
  ring

theorem three_band_margin (w m1 m2 m3 e1 e2 e3 : ℚ)
    (h1 : 1 / 2 - 1 / 408 ≤ m1)
    (h2 : 1 / 6 - 1 / 408 ≤ m2)
    (h3 : 1 / 6 - 1 / 408 ≤ m3)
    (he1 : e1 ≤ 1 / 408)
    (he2 : e2 ≤ 3 / 408)
    (he3 : e3 ≤ 7 / 408)
    (hw : m1 / 2 + 3 * m2 / 4 + 7 * m3 / 8 -
      e1 / 2 - e2 / 4 - e3 / 8 ≤ w) :
    49 / 96 ≤ w := by
  linarith

end Brocard.VDeepDraft
