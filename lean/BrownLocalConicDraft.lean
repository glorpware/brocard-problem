import Mathlib

/-! Auxiliary conic-to-Pell identity. Uncompiled draft only; it is not
a formal proof of the local-global theorem or of denominator growth. -/

namespace Brocard.Analytic

theorem conic_to_pell {R : Type*} [CommRing R] {d c u v : R}
    (h : d * v ^ 2 - c * u ^ 2 = 1) :
    (2 * d * v ^ 2 - 1) ^ 2 - 4 * (d * c) * (u * v) ^ 2 = 1 := by
  calc
    (2 * d * v ^ 2 - 1) ^ 2 - 4 * (d * c) * (u * v) ^ 2 =
        1 + 4 * d * v ^ 2 * (d * v ^ 2 - c * u ^ 2 - 1) := by ring
    _ = 1 := by rw [h]; ring

end Brocard.Analytic
