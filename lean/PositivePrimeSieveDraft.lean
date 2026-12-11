import Mathlib

/-! Auxiliary algebra for the positive-only external-prime test.
Uncompiled draft; not a formalization of the character or density theorem. -/

namespace Brocard.Analytic

theorem positive_prime_sign_product {R : Type*} [CommRing R] {f t : R}
    (h : t * t = f + 1) :
    (2 * (t + 1)) * (2 * (1 - t)) = -4 * f := by
  calc
    (2 * (t + 1)) * (2 * (1 - t)) = 4 * (1 - t * t) := by ring
    _ = -4 * f := by rw [h]; ring

theorem positive_prime_quartic {R : Type*} [CommRing R] {f t z : R}
    (h : t * t = f + 1) (hz : z * z = 2 * (t + 1)) :
    (z * z) * (z * z) - 4 * (z * z) - 4 * f = 0 := by
  calc
    (z * z) * (z * z) - 4 * (z * z) - 4 * f =
        4 * (t * t - (f + 1)) := by rw [hz]; ring
    _ = 0 := by rw [h]; ring

end Brocard.Analytic
