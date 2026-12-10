import Mathlib

/-! Auxiliary algebra for A8.78–79. Standalone, unbuilt draft; not a
formalization of the Kummer-rank, Chebotarev, or valuation-mass arguments. -/

namespace Brocard.CubicRankDraft

theorem trace_factor (w : ℤ) :
    (w - 1)^2 * (w + 2) = w^3 - 3*w + 2 := by
  ring

theorem sum_square {R : Type*} [CommRing R] (a b : R) (hs : a+b=1) :
    a^2+b^2 = 1-2*a*b := by
  calc
    a^2+b^2 = (a+b)^2-2*a*b := by ring
    _ = 1-2*a*b := by rw [hs]; ring

theorem trace_capacity (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : y ≤ 2*x) : y^3 ≤ 4*x^2*y := by
  have hsq : y^2 ≤ (2*x)^2 := by nlinarith
  have hmul := mul_le_mul_of_nonneg_right hsq hy
  nlinarith

end Brocard.CubicRankDraft
