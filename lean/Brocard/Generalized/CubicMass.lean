import Mathlib
import Brocard.Generalized.SignedCubeGap

/-!
Claim J5.4: a forced divisor of m − a bounds the common factor of cubic bases.
-/

namespace Brocard.EqualPowers

/-- Integer certificate obtained by combining a forced divisor with the cubic gap. -/
theorem cubic_mass_bound {m a g M F : ℤ} (ha : a ≤ m) (hM : 0 ≤ M)
    (h : M ≤ 3*g^2*(m-a)) (hf : F = m^3-a^3) :
    M^3 ≤ 108*g^6*F := by
  have hpow := pow_le_pow_left₀ hM h 3
  have hgap := mul_le_mul_of_nonneg_left (signed_cube_gap ha) (show 0 ≤ 27*g^6 by positivity)
  calc M^3 ≤ (3*g^2*(m-a))^3 := hpow
       _ = (27*g^6)*(m-a)^3 := by ring
       _ ≤ (27*g^6)*(4*(m^3-a^3)) := hgap
       _ = 108*g^6*F := by rw [hf]; ring

end Brocard.EqualPowers
