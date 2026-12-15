import Mathlib

/-!
Claims E3.143 and E3.149. For adjoint maps whose composite
is multiplication by 2^k, lifts of a pair with nonzero
pairing killed by two pair to exact order 2^(k+1).

Uncompiled draft. Use k = 2 for order eight and k = 3 for
order sixteen. The adjoint identity and the chosen lifts are
inputs. Neither group needs to be finite.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

variable {A B D : Type*} [AddCommGroup A] [AddCommGroup B] [AddCommGroup D]

theorem pairing_order (k : ℕ) (f : A →+ B) (g : B →+ A)
    (b : A →+ A →+ D) (c : B →+ B →+ D)
    (adj : ∀ y x, c y (f x) = b (g y) x)
    (comp : ∀ z, f (g z) = (2^k : ℕ) • z)
    (y z : B) (h : b (g y) (g z) ≠ 0) (hz : (2 : ℕ) • g z = 0) :
    addOrderOf (c y z) = 2^(k+1) := by
  have he : (2^k : ℕ) • c y z = b (g y) (g z) := by
    rw [← map_nsmul, ← comp, adj]
  apply addOrderOf_eq_prime_pow (p := 2) (n := k)
  · rwa [he]
  · rw [pow_succ', ← smul_smul, he, ← map_nsmul, hz, map_zero]

end Brocard.Draft.Frey
