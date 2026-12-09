import Brocard.Arithmetic.ExceptionalExpansion

/-!
Claim A10.25: if n! + 1 = m², m = w² + p + 1, p is an odd prime and p divides w, then the
exponent of p in A = (n! − p(p + 2)) / p² is twice the exponent of p in w/p; in particular
it is even. When A = 0 both sides are 0 by Mathlib's convention for the valuation of zero.
-/

namespace Brocard.ExceptionalPrime

/-- In the exceptional-prime configuration, the valuation of the normalized
displacement is twice the valuation of `w/p`. This includes the zero case under
Mathlib's convention `padicValInt p 0 = 0`. -/
theorem exceptional_displacement_valuation {n m w p : ℕ} (hp : p.Prime)
    (hp2 : p ≠ 2) (hB : Brocard.IsSolution n m)
    (hroot : m = w ^ 2 + (p + 1)) (hw : p ∣ w) :
    padicValInt p (displacement n p) = 2 * padicValNat p (w / p) := by
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨z, hz, _, hA⟩ := exceptional_factorial_expansion hp.ne_zero hB hroot hw
  have hdiv : w / p = z := by rw [hz, Nat.mul_div_cancel_left _ hp.pos]
  rw [hdiv, hA]
  by_cases hz0 : z = 0
  · simp [hz0]
  have hz0' : (z : ℤ) ≠ 0 := by exact_mod_cast hz0
  have hunit : ¬ (p : ℤ) ∣ 2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2 := by
    intro hd
    have hh := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr hd
    push_cast at hh
    simp only [ZMod.natCast_self, zero_add, zero_pow (by decide : 2 ≠ 0),
      zero_mul, add_zero, mul_one] at hh
    have hd2 : p ∣ 2 := (ZMod.natCast_eq_zero_iff 2 p).mp hh
    rcases (Nat.dvd_prime Nat.prime_two).mp hd2 with he | he
    · exact hp.ne_one he
    · exact hp2 he
  have hunit0 : 2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2 ≠ 0 := by
    intro he
    exact hunit (he ▸ dvd_zero _)
  rw [padicValInt.mul (pow_ne_zero 2 hz0') hunit0,
    padicValInt.eq_zero_of_not_dvd hunit, add_zero, pow_two,
    padicValInt.mul hz0' hz0', padicValInt.of_nat]
  omega

end Brocard.ExceptionalPrime
