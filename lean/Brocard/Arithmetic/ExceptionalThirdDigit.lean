import Brocard.Arithmetic.ExceptionalExpansion
import Brocard.Arithmetic.LowerSquareWindow

/-!
Claim A10.24: if n ≥ 32, n! + 1 = m² and m = w² + s with 2 ≤ s < n, then there is a prime p
with s = p + 1, n < 2p, p ≡ 5 or 7 (mod 8) and p dividing w, such that A/2 is a square
modulo p (zero allowed), where A = (n! − p(p + 2)) / p².
-/

namespace Brocard.ExceptionalPrime

private theorem two_ne_zero {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) :
    (2 : ZMod p) ≠ 0 := by
  intro h
  have hd : p ∣ 2 := (ZMod.natCast_eq_zero_iff 2 p).mp h
  rcases (Nat.dvd_prime Nat.prime_two).mp hd with he | he
  · exact hp.ne_one he
  · exact hp2 he

/-- Every close lower square supplies an exceptional prime for which the third
factorial digit, after its forced normalization, is a square modulo that prime.
The square-residue condition includes zero. -/
theorem lower_square_third_digit {n m w s : ℕ} (hn : 32 ≤ n)
    (hB : Brocard.IsSolution n m) (hroot : m = w ^ 2 + s)
    (hs : 2 ≤ s) (hu : s < n) :
    ∃ p : ℕ, p.Prime ∧ s = p + 1 ∧ n < 2 * p ∧
      (p % 8 = 5 ∨ p % 8 = 7) ∧ p ∣ w ∧
      IsSquare (((displacement n p : ℤ) : ZMod p) * (2 : ZMod p)⁻¹) := by
  obtain ⟨p, j, k, hp, he, hhalf, hclasses, hw, _⟩ :=
    Brocard.LowerGap.lower_square_window hn hB hroot hs hu
  letI : Fact p.Prime := ⟨hp⟩
  have hp2 : p ≠ 2 := by omega
  have htwo := two_ne_zero hp hp2
  obtain ⟨z, _, _, hA⟩ := exceptional_factorial_expansion hp.ne_zero hB
    (he ▸ hroot) hw
  have hAz := congrArg (Int.castRingHom (ZMod p)) hA
  change ((displacement n p : ℤ) : ZMod p) =
    (((z : ℤ) ^ 2 * (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2) : ℤ) :
      ZMod p) at hAz
  push_cast at hAz
  simp only [ZMod.natCast_self, zero_add, zero_pow (by decide : 2 ≠ 0),
    zero_mul, add_zero, mul_one] at hAz
  refine ⟨p, hp, he, hhalf, hclasses, hw, (z : ZMod p), ?_⟩
  rw [hAz]
  rw [mul_assoc, mul_inv_cancel₀ htwo, mul_one, pow_two]

end Brocard.ExceptionalPrime
