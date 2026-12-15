import Mathlib

/-!
Claim E3.94. On the vectors satisfying the local parity conditions,
the symmetric matrix in (2) gives an alternating form.

Uncompiled draft. The two linear identities are inputs. For a product d
they come from d = 1 mod 4 and (D / d) = 1 by reciprocity. The local
symbols and the descent calculation are external.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

private theorem bit_sq (a : ZMod 2) : a ^ 2 = a := by
  exact (show ∀ z : ZMod 2, z ^ 2 = z by decide) a

/-- u and v encode the primes 3 mod 4. The diagonal of the perturbation is
given by s and t. The two off-diagonal terms specialize to the same scalar. -/
theorem twist_alternating {P Q : Type*} [Fintype P] [Fintype Q]
    (u s x : P → ZMod 2) (v t y : Q → ZMod 2) (cross : ZMod 2)
    (hfour : (∑ p, u p * x p) = ∑ q, v q * y q)
    (hD : (∑ p, s p * x p) + (∑ q, t q * y q) = ∑ q, v q * y q) :
    (∑ p, u p * x p) ^ 2 + cross + cross +
      ((∑ p, s p * x p ^ 2) + (∑ q, t q * y q ^ 2)) = 0 := by
  simp only [bit_sq, hD, hfour]
  have htwo : (2 : ZMod 2) = 0 := by decide
  generalize (∑ q, v q * y q) = z
  rw [show z + cross + cross + z = 2 * (z + cross) by ring, htwo, zero_mul]

end Brocard.Draft.Frey
