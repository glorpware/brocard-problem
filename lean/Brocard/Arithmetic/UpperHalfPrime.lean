import Mathlib.Data.Nat.Choose.Factorization

/-!
Claim A3.4: a prime p with n/2 < p ≤ n divides n! exactly once.
-/

namespace Brocard

/-- A prime in the upper half of the factorial appears to exponent exactly one. -/
theorem factorial_valuation_one_upper_half {p n : ℕ} (hp : p.Prime)
    (hle : p ≤ n) (hhalf : n < 2*p) : n.factorial.factorization p = 1 := by
  have hn : n ≠ 0 := Nat.ne_of_gt (lt_of_lt_of_le hp.pos hle)
  have hp2 : n < p^2 := calc
    n < 2*p := hhalf
    _ ≤ p*p := Nat.mul_le_mul_right p hp.two_le
    _ = p^2 := (pow_two p).symm
  have hf := Nat.factorization_factorial hp (Nat.log_lt_of_lt_pow hn hp2)
  have hs : Finset.Ico (1 : ℕ) 2 = {1} := by decide
  have hq : n / p = 1 := by
    have hu := (Nat.div_lt_iff_lt_mul hp.pos).mpr hhalf
    have hl : 1 ≤ n / p := Nat.le_div_iff_mul_le hp.pos |>.mpr (by simpa using hle)
    omega
  simpa [hs, hq] using hf

end Brocard
