import Mathlib.Data.Nat.Choose.Factorization

/-!
Claim V1.9. The valuation left after removing two half factorials
is the number of odd quotients in the Legendre sum, for either parity of n.
-/

namespace Brocard.Carries

theorem carry_count {n p b : ℕ} (hp : p.Prime) (hb : Nat.log p n < b) :
    n.factorial.factorization p =
      (∑ i ∈ Finset.Ico 1 b, (n / p ^ i) % 2) +
        2 * (n / 2).factorial.factorization p := by
  have hsmall : Nat.log p (n / 2) < b :=
    (Nat.log_mono_right (Nat.div_le_self n 2)).trans_lt hb
  rw [Nat.factorization_factorial hp hb, Nat.factorization_factorial hp hsmall,
      Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [Nat.div_div_eq_div_mul, Nat.mul_comm 2 (p ^ i), ← Nat.div_div_eq_div_mul]
  exact (Nat.mod_add_div _ _).symm

end Brocard.Carries
