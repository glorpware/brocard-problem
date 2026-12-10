import Brocard.Problem.Statement

/-!
Claim V1.1. Splitting off the square of the half factorial gives the exact
Pell coefficient, including the extra odd factor when n is odd.
-/

namespace Brocard.Carries

def coefficient (n : ℕ) : ℕ :=
  let h := n / 2
  (if n % 2 = 0 then 1 else n) * (h + h).choose h

theorem half_factorial_iff (n m : ℕ) :
    IsSolution n m ↔ coefficient n * (n / 2).factorial ^ 2 + 1 = m ^ 2 := by
  have h (k : ℕ) : (k + k).choose k * k.factorial ^ 2 = (k + k).factorial := by
    rw [pow_two, ← mul_assoc, Nat.add_choose_mul_factorial_mul_factorial]
  unfold IsSolution coefficient
  dsimp only
  split
  · rw [one_mul, h]
    have he : n / 2 + n / 2 = n := by omega
    rw [he]
  · rw [mul_assoc, h]
    have he : n / 2 + n / 2 + 1 = n := by omega
    have hf : n.factorial = n * (n / 2 + n / 2).factorial := by
      simpa only [he] using Nat.factorial_succ (n / 2 + n / 2)
    rw [hf]

end Brocard.Carries
