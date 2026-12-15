import Mathlib

/-!
Claim E3.100. The diagonal sign of the adjusted matrix equals
the Legendre symbol of the coordinate prime at the twisting prime.

Uncompiled draft. This is the reciprocity step for the two possible
classes of the twisting prime. The pairing formula is an input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open ZMod

theorem prime_diagonal {p ℓ : ℕ} [hp : Fact p.Prime] [Fact ℓ.Prime]
    (ho : p ≠ 2) (hℓ : ℓ ≠ 2) (h : ℓ % 4 = 1 ∨ ℓ % 4 = 3) :
    legendreSym ℓ p =
      if ℓ % 4 = 1 then legendreSym p ℓ
      else legendreSym p (-1) * legendreSym p ℓ := by
  rcases h with h | h
  · rw [if_pos h]
    exact (legendreSym.quadratic_reciprocity_one_mod_four h ho).symm
  · rw [if_neg (by omega : ℓ % 4 ≠ 1), legendreSym.quadratic_reciprocity' ho hℓ,
      mul_comm (p / 2) (ℓ / 2), pow_mul, neg_one_pow_div_two_of_three_mod_four h,
      legendreSym.at_neg_one ho, χ₄_eq_neg_one_pow (hp.out.eq_two_or_odd.resolve_left ho)]

end Brocard.Draft.Frey
