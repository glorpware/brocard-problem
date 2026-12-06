import Mathlib

/-!
Claim A7.2: if a prime p has v_p(n!) = r then n < (r + 1)·p and (p − 1)·r ≤ n.
-/

namespace Brocard.Distribution

/-- A single factorial valuation occupies one multiplicatively short interval. -/
theorem exact_valuation_interval {p n r : ℕ} (hp : p.Prime)
    (hr : n.factorial.factorization p = r) :
    n < (r+1)*p ∧ (p-1)*r ≤ n := by
  have hs := Nat.factorization_factorial (n := n) hp (show Nat.log p n < Nat.log p n+2 by omega)
  have hmem : 1 ∈ Finset.Ico 1 (Nat.log p n+2) := by simp
  have hh := Finset.single_le_sum (f := fun i : ℕ => n / p^i) (fun _ _ => Nat.zero_le _) hmem
  rw [← hs, hr] at hh
  change n / p^1 ≤ r at hh
  rw [pow_one] at hh
  have hbound := Nat.factorization_factorial_le_div_pred hp n
  rw [hr] at hbound
  constructor
  · exact (Nat.div_lt_iff_lt_mul hp.pos).mp (by omega)
  · exact (Nat.mul_comm r (p-1)) ▸ (Nat.le_div_iff_mul_le (by have := hp.two_le; omega)).mp hbound

end Brocard.Distribution
