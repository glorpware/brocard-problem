import Brocard.Arithmetic.DyadicDigits

/-! Claim A11.10: residue criterion for common odd factorial valuations. -/

namespace Brocard.Dyadic

/-- A prime above `sqrt (2*n)` divides both squarefree factorial kernels exactly
when its quotient at the larger index is congruent to three modulo four. -/
theorem pair_odd_iff_residue_three {p n : ℕ} (hp : p.Prime) (hb : 2 * n < p ^ 2) :
    (n.factorial.factorization p % 2 = 1 ∧
      (2 * n).factorial.factorization p % 2 = 1) ↔
      ((2 * n) / p) % 4 = 3 := by
  have hlo := dyadic_digit (T := 2 * n) (i := 1) hp hb
  have hhi := dyadic_digit (T := 2 * n) (i := 0) hp hb
  norm_num at hlo hhi
  rw [hlo, hhi]
  omega

end Brocard.Dyadic
