import Mathlib

/-!
Claim J5.3: for a ≤ m, (m − a)³ ≤ 4(m³ − a³).
-/

namespace Brocard.EqualPowers

/-- Signed cubes allow a root gap of at most the cube root of four times F. -/
theorem signed_cube_gap {m a : ℤ} (h : a ≤ m) :
    (m-a)^3 ≤ 4*(m^3-a^3) := by
  have hh := mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (m+a))
  nlinarith only [hh]

/-- Factor-pair identity for exhaustive signed-cube enumeration. -/
theorem cube_divisor_identity (m a : ℤ) :
    4*(m^3-a^3) = (m-a)*((m-a)^2+3*(m+a)^2) := by ring

end Brocard.EqualPowers
