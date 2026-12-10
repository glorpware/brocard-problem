import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum.Basic

/-! Claim U1.10. Pair the factors between two reflected factorials.
The identity is integral and does not require primality of the center parameter. -/

namespace Brocard.PrimeJets

/-- Product of p² minus the successive odd squares 1,9,...,(2r-1)². -/
def oddSquareProduct (p : ℤ) : ℕ → ℤ
  | 0 => 1
  | r + 1 => (p ^ 2 - (2 * (r : ℤ) + 1) ^ 2) * oddSquareProduct p r

/-- With a+b=p-1 and b=a+2r, the left hand side is 4^r times b!/a!. -/
theorem reflected_factorial_product (a r : ℕ) :
    (4 : ℤ) ^ r * ((a + 1).ascFactorial (2 * r) : ℤ) =
      oddSquareProduct (2 * ((a : ℤ) + r) + 1) r := by
  induction r generalizing a with
  | zero => simp [oddSquareProduct]
  | succ r ih =>
    have hf : (a + 1).ascFactorial (2 * (r + 1)) =
        (a + 2 * r + 2) * ((a + 1) * (a + 2).ascFactorial (2 * r)) := by
      rw [show 2 * (r + 1) = (2 * r + 1).succ by omega, Nat.ascFactorial_succ,
        show a + 1 + (2 * r + 1) = a + 2 * r + 2 by omega]
      rw [show 2 * r + 1 = 1 + 2 * r by omega, ← Nat.ascFactorial_mul_ascFactorial]
      simp [Nat.ascFactorial]
    rw [hf, oddSquareProduct, pow_succ]
    push_cast
    have h := ih (a + 1)
    rw [Nat.cast_add, Nat.cast_one] at h
    rw [show 2 * ((a : ℤ) + (r + 1 : ℤ)) + 1 =
      2 * ((a : ℤ) + 1 + r) + 1 by ring, ← h]
    ring

end Brocard.PrimeJets
