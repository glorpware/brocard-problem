import Mathlib

/-!
Claim H1.1: if x² = n! + a and p ≤ n is prime, then a is a square modulo p.
-/

namespace Brocard.FactorialWindow

/-- The offset itself must be a square modulo each factorial prime. -/
theorem offset_square_mod {n p : ℕ} (x a : ℤ) (hp : Nat.Prime p) (hpn : p≤n)
    (h : x^2 = n.factorial+a) : IsSquare (a : ZMod p) := by
  have hd := Nat.dvd_factorial hp.pos hpn
  have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hd
  have he := congrArg (Int.castRingHom (ZMod p)) h
  change ((x^2 : ℤ) : ZMod p) = (((n.factorial : ℤ)+a : ℤ) : ZMod p) at he
  push_cast at he
  rw [hz, zero_add] at he
  exact (isSquare_iff_exists_sq _).mpr ⟨x,he.symm⟩

end Brocard.FactorialWindow
