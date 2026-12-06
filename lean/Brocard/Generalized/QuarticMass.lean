import Mathlib

/-!
Claim J5.5: a bound on the primitive cofactor bounds F by 4g⁴T².
-/

namespace Brocard.EqualPowers

/-- The quartic cofactor at primitive bases controls the gcd of the original bases. -/
theorem quartic_mass_bound {u v g T F : ℤ} (hf : F = (g*u)^4-(g*v)^4)
    (hs : u^2+v^2 ≤ 2*T) : F ≤ 4*g^4*T^2 := by
  have lb : 0 ≤ u^2+v^2 := by positivity
  have hpow := pow_le_pow_left₀ lb hs 2
  have he : u^4-v^4 ≤ (u^2+v^2)^2 := by
    have hh := mul_nonneg (sq_nonneg v) lb
    nlinarith only [hh]
  calc F = g^4*(u^4-v^4) := by rw [hf]; ring
       _ ≤ g^4*((2*T)^2) := mul_le_mul_of_nonneg_left (he.trans hpow) (by positivity)
       _ = 4*g^4*T^2 := by ring

end Brocard.EqualPowers
