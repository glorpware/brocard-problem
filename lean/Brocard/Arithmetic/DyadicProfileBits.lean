import Mathlib.Data.Nat.Bitwise

/-!
Claim A11.6.
Finite binary profiles encode residues modulo a power of two.
The bit numbered zero is the least significant bit.
-/

namespace Brocard.Dyadic

/-- Equality of the first `s` quotient-parity digits is equivalent to one residue
condition, provided the target code lies in the canonical residue range. -/
theorem binary_profile_iff_residue (x r s : ℕ) (hr : r < 2 ^ s) :
    (∀ i < s, (x / 2 ^ i) % 2 = (r / 2 ^ i) % 2) ↔ x % 2 ^ s = r := by
  constructor
  · intro h
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_mod_two_pow]
    by_cases hi : i < s
    · simp only [hi, decide_true, Bool.true_and]
      simp only [Nat.testBit_eq_decide_div_mod_eq, h i hi]
    · have hri : r < 2 ^ i :=
        hr.trans_le (Nat.pow_le_pow_right (by decide) (Nat.le_of_not_gt hi))
      simp [hi, Nat.testBit_lt_two_pow hri]
  · intro h i hi
    have hb := congrArg (fun z : ℕ => z.testBit i) h
    simp only [Nat.testBit_mod_two_pow, hi, decide_true, Bool.true_and] at hb
    have hn := congrArg Bool.toNat hb
    simpa only [Nat.toNat_testBit] using hn

end Brocard.Dyadic
