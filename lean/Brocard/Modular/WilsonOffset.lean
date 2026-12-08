import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Data.ZMod.Factorial
import Mathlib.NumberTheory.Wilson
import Mathlib.Tactic

/-! Claim B3. Wilson's theorem reduces the quadratic-residue test for n!+1
at a prime p=n+k+1 to a test involving k! only. -/

namespace Brocard

/-- The sign in the short complementary factorial at a prime above n. -/
theorem wilson_tail_mul {n k p : ℕ} (hp : p.Prime) (hsize : n + k + 1 = p) :
    (n.factorial : ZMod p) * (k.factorial : ZMod p) = (-1 : ZMod p) ^ (k + 1) := by
  letI : Fact p.Prime := ⟨hp⟩
  have hf := Nat.factorial_mul_descFactorial (n := p - 1) (k := k) (by omega)
  rw [show p - 1 - k = n by omega] at hf
  have h := congrArg (Nat.castRingHom (ZMod p)) hf
  change ((n.factorial * (p - 1).descFactorial k : ℕ) : ZMod p) =
    ((p - 1).factorial : ZMod p) at h
  rw [Nat.cast_mul, ZMod.cast_descFactorial (by omega : k ≤ p), ZMod.wilsons_lemma] at h
  rw [pow_succ]
  rcases Nat.even_or_odd k with hpar | hpar
  · rw [hpar.neg_one_pow] at h ⊢
    simpa using h
  · rw [hpar.neg_one_pow] at h ⊢
    linear_combination -h

/-- The reduced test is equivalent to the original test, including zero residues. -/
theorem wilson_offset_square_iff {n k p : ℕ} (hp : p.Prime) (hsize : n + k + 1 = p) :
    IsSquare ((n.factorial : ZMod p) + 1) ↔
    IsSquare ((k.factorial : ZMod p) * (k.factorial + (-1 : ZMod p) ^ (k + 1))) := by
  letI : Fact p.Prime := ⟨hp⟩
  have ht : (k.factorial : ZMod p) ≠ 0 := by
    rw [Ne, ZMod.natCast_eq_zero_iff, hp.dvd_factorial]
    omega
  have hw := wilson_tail_mul hp hsize
  rw [← hw]
  constructor
  · rintro ⟨w, hw⟩
    refine ⟨w * k.factorial, ?_⟩
    linear_combination (k.factorial : ZMod p)^2 * hw
  · rintro ⟨w, hw⟩
    refine ⟨w / k.factorial, ?_⟩
    field_simp [ht]
    linear_combination hw

end Brocard
