import Mathlib

/-!
Claim B8.10: a prime with 2p ≤ n < 3p and n < p² has exponent 2 in n!.
-/

namespace Brocard.PrimeMatrix

/-- The terminal one-third to one-half prime slice consists of second-descent
columns, since it occurs twice in the factorial. -/
theorem terminal_exponent {p n : ℕ} (hp : p.Prime) (hlo : 2*p ≤ n)
    (hhi : n < 3*p) (hsq : n < p^2) : n.factorial.factorization p = 2 := by
  have hn : n ≠ 0 := by have := hp.two_le; omega
  rw [Nat.factorization_factorial hp ((Nat.log_lt_iff_lt_pow hp.one_lt hn).2 hsq)]
  have hset : Finset.Ico 1 2 = {1} := by decide
  rw [hset, Finset.sum_singleton, pow_one]
  exact Nat.div_eq_of_lt_le hlo hhi

end Brocard.PrimeMatrix
