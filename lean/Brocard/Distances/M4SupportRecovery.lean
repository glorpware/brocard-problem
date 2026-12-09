import Mathlib.Data.Nat.Factorization.Basic
import Brocard.Distances.DifferenceValuation

/-!
Claim M4.11: the exact support of the base recovers the first base power from
the full prime-power blocks of the difference. This does not assume abc.
-/

namespace Brocard.CommonBase

/-- Every selected base prime contributes its entire valuation in the
unshifted difference. Thus a choice of the exact prime support fixes `b^i`,
even when the base, the exponent and the common shift were initially unbounded. -/
theorem recover_power_from_support {F R p b i d : ℕ} (hb : 2 ≤ b) (hd : 1 ≤ d)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    b ^ i = ∏ q ∈ b.primeFactors, q ^ padicValNat q (F * (R - 1)) := by
  have hprod : (∏ q ∈ b.primeFactors, q ^ b.factorization q) = b :=
    Nat.factorization_prod_pow_eq_self (by omega)
  calc
    b ^ i = (∏ q ∈ b.primeFactors, q ^ b.factorization q) ^ i := by rw [hprod]
    _ = ∏ q ∈ b.primeFactors, q ^ (i * b.factorization q) := by
      rw [← Finset.prod_pow]
      apply Finset.prod_congr rfl
      intro q _
      rw [mul_comm i, pow_mul]
    _ = ∏ q ∈ b.primeFactors, q ^ padicValNat q (F * (R - 1)) := by
      apply Finset.prod_congr rfl
      intro q hq
      have hprime := Nat.prime_of_mem_primeFactors hq
      have hdiv := Nat.dvd_of_mem_primeFactors hq
      rw [Nat.factorization_def _ hprime,
        difference_valuation hprime hdiv hb hd h₁ h₂]

end Brocard.CommonBase
