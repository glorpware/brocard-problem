import Mathlib

/-!
Claim B7.1: for a prime p = 2h + 1, (−1)^h (h!)² ≡ −1 (mod p).
-/

namespace Brocard.HalfWilson

/-- Wilson reflected about the midpoint, before choosing the parity of h. -/
theorem signed_half_factorial {h p : ℕ} [Fact p.Prime] (hp : p = 2*h+1) :
    (-1 : ZMod p)^h * (h.factorial : ZMod p)^2 = -1 := by
  have e := Nat.factorial_mul_descFactorial (n := p-1) (k := h) (by omega)
  rw [show p-1-h = h by omega] at e
  have ec := congrArg (Nat.castRingHom (ZMod p)) e
  change ((h.factorial * (p-1).descFactorial h : ℕ) : ZMod p) = ((p-1).factorial : ZMod p) at ec
  rw [Nat.cast_mul] at ec
  rw [ZMod.cast_descFactorial (by omega : h ≤ p), ZMod.wilsons_lemma] at ec
  linear_combination ec

theorem midpoint_zero {n p : ℕ} (hp : p=2*n+1) :
    2*(n : ZMod p)+1=0 := by
  have e : ((2*n+1 : ℕ) : ZMod p)=0 := by rw [←hp]; simp
  push_cast at e
  exact e

end Brocard.HalfWilson
