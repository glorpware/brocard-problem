import Mathlib

/-!
Claim E3.104. In the negative-sign pairing a pair of distinct
prime generators on the upper side has trivial product if one
prime is 1 modulo 4 or equal to 2. The nonsquare dyadic branch
gives a sum-of-squares identity.

Uncompiled draft. This treats the reciprocity and algebra steps.
The local Hilbert symbol calculation and its support are inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open ZMod

theorem regular_pair {p q : ℕ} [Fact p.Prime] [Fact q.Prime] (hne : p ≠ q)
    (hr : p = 2 ∨ p % 4 = 1) :
    (if p = 2 then χ₈ q else legendreSym p q) *
      (if q = 2 then χ₈ p else legendreSym q p) = 1 := by
  have hpq : ((q : ℤ) : ZMod p) ≠ 0 := mod_cast prime_ne_zero p q hne
  have hqp : ((p : ℤ) : ZMod q) ≠ 0 := mod_cast prime_ne_zero q p hne.symm
  by_cases hp : p = 2
  · have hq : q ≠ 2 := by omega
    rw [if_pos hp, if_neg hq, ← legendreSym.at_two hq,
      show (p : ℤ) = 2 by omega, ← pow_two]
    apply legendreSym.sq_one
    rw [show (p : ℤ) = 2 by omega] at hqp
    exact hqp
  rw [if_neg hp]
  by_cases hq : q = 2
  · rw [if_pos hq, ← legendreSym.at_two hp, show (q : ℤ) = 2 by omega, ← pow_two]
    apply legendreSym.sq_one
    rw [show (q : ℤ) = 2 by omega] at hpq
    exact hpq
  rw [if_neg hq, legendreSym.quadratic_reciprocity_one_mod_four (hr.resolve_left hp) hq,
    ← pow_two, legendreSym.sq_one p hpq]

theorem negative_dyadic {K : Type*} [Field K] {a b x y t : K}
    (hx : x ≠ 0) (ht : t ≠ 0) (hs : x - b = -(t ^ 2))
    (he : y ^ 2 = x * (x - b) * (x - a)) :
    a / x = 1 + (y / (x * t)) ^ 2 := by
  rw [div_pow, he, hs]
  field_simp <;> ring

end Brocard.Draft.Frey
