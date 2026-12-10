import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.NumberTheory.Wilson
import Mathlib.Algebra.Group.Even
import Mathlib.Tactic.LinearCombination

/-! Claim U1.1. The complementary factorial defect is an exact integer
multiple of n!+1 by a factor coprime to the external prime. -/

namespace Brocard.PrimeJets

/-- The complete integer Wilson quotient, rather than only its residue. -/
def wilsonQuotient (p : ℕ) : ℕ := ((p - 1).factorial + 1) / p

/-- The product (p-1)(p-2)...(p-k), with the empty product equal to one. -/
def complementaryTail (p k : ℕ) : ℕ := (p - 1).descFactorial k

/-- Clearing a unit tail preserves the exact factorial successor. -/
theorem complementary_factorial_defect {n k p : ℕ} (hp : p.Prime)
    (hsize : n + k + 1 = p) :
    ((n.factorial + 1 : ℕ) : ℤ) * complementaryTail p k =
      (complementaryTail p k : ℤ) - 1 + (p : ℤ) * wilsonQuotient p ∧
      ¬ p ∣ complementaryTail p k := by
  letI : Fact p.Prime := ⟨hp⟩
  have hf := Nat.factorial_mul_descFactorial (n := p - 1) (k := k) (by omega)
  rw [show p - 1 - k = n by omega] at hf
  change n.factorial * complementaryTail p k = (p - 1).factorial at hf
  have hd : p ∣ (p - 1).factorial + 1 := by
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    simp only [Nat.cast_add, Nat.cast_one, ZMod.wilsons_lemma, neg_add_cancel]
  have hw : p * wilsonQuotient p = (p - 1).factorial + 1 := by
    exact Nat.mul_div_cancel' hd
  constructor
  · have hfz : (n.factorial : ℤ) * complementaryTail p k = ((p - 1).factorial : ℤ) := by exact_mod_cast hf
    have hwz : (p : ℤ) * wilsonQuotient p = ((p - 1).factorial : ℤ) + 1 := by exact_mod_cast hw
    push_cast
    linear_combination hfz - hwz
  · intro ht
    have hfact : p ∣ (p - 1).factorial := by
      rw [← hf]
      exact dvd_mul_of_dvd_right ht _
    have hle := (hp.dvd_factorial).mp hfact
    omega

end Brocard.PrimeJets
