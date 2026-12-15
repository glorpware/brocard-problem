import Mathlib

/-!
Claim E3.129. At a prime common to the two class representatives,
the residue of F/d is the negative of (sX + 1)² for the chosen sign.

Uncompiled draft. The divided line equation is an input. The
sign choice, nonzero denominator and square root of -1 are explicit.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem shared_prime_square {K : Type*} [Field K] (s t X q i : K)
    (hs : 2*s ≠ 0) (ht : t^2 = -(s^2))
    (he : q = X - (t^2 * X^2 - 1) / (2*s))
    (hi : i^2 = -1) (hx : s*X + 1 ≠ 0) :
    ∃ z : K, z ≠ 0 ∧ (-2*s)*q = z^2 := by
  have hi' : i ≠ 0 := by
    intro h
    rw [h, zero_pow (by decide : 2 ≠ 0)] at hi
    exact neg_ne_zero.mpr one_ne_zero hi.symm
  refine ⟨i*(s*X+1), mul_ne_zero hi' hx, ?_⟩
  rw [he, ht, mul_pow i, hi]
  calc
    _ = -(2*s)*X + (2*s)*((-(s^2)*X^2-1)/(2*s)) := by ring
    _ = _ := by rw [mul_div_cancel₀ _ hs]; ring

end Brocard.Draft.Frey
