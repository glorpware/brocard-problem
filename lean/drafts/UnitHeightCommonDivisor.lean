import Mathlib

/-!
Claim A4.60. The common divisor of h and K² divides p², and the
common divisor of j and L² divides q². The next quotient absorbs
the factors that could not be cancelled in the third reduction.

Uncompiled draft. This is the divisibility step. The growth estimates
and the sign argument are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

private theorem next_divides {a b x y z t : ℤ} (hc : IsCoprime b x)
    (he : x * y = a * z + b * t) : gcd a (b ^ 2) ∣ y ^ 2 := by
  have hb : gcd a b ∣ b := gcd_dvd_right _ _
  have hx : IsCoprime (gcd a b) x := hc.of_isCoprime_of_dvd_left hb
  have hy : gcd a b ∣ y := by
    apply hx.dvd_of_dvd_mul_left
    rw [he]
    exact dvd_add (dvd_mul_of_dvd_left (gcd_dvd_left _ _) _) (dvd_mul_of_dvd_left hb _)
  exact (gcd_pow_right_dvd_pow_gcd (a := a) (b := b) (k := 2)).trans
    (pow_dvd_pow_of_dvd hy 2)

theorem common_divisors {K L h j e f p q : ℤ}
    (hK : IsCoprime K e) (hL : IsCoprime L f)
    (hp : e * p = h * j + K * L ^ 2) (hq : f * q = h * j - K ^ 2 * L) :
    gcd h (K ^ 2) ∣ p ^ 2 ∧ gcd j (L ^ 2) ∣ q ^ 2 := by
  refine ⟨next_divides hK hp, next_divides (z := h) (t := -(K ^ 2)) hL ?_⟩
  linear_combination hq

end Brocard.Draft.UnitHeight
