import Mathlib

/-!
Claim A8.28: for any natural N and decidable predicate P, the product of its selected
prime-power blocks is nonzero and its factorization is exactly the factorization of N
filtered by P.
-/

namespace Brocard.OddCapacity

def blockCapacity (N : ℕ) (P : ℕ → Prop) [DecidablePred P] : ℕ :=
  (N.factorization.filter P).prod (fun p e => p ^ e)

theorem block_capacity_factorization (N : ℕ) (P : ℕ → Prop) [DecidablePred P] :
    blockCapacity N P ≠ 0 ∧
      (blockCapacity N P).factorization = N.factorization.filter P := by
  have hp : ∀ p : ℕ, p ∈ (N.factorization.filter P).support → p.Prime := by
    intro p h
    have hm : p ∈ N.factorization.support :=
      (Finset.mem_filter.mp (by simpa only [Finsupp.support_filter] using h)).1
    have hn := Finsupp.mem_support_iff.mp hm
    by_contra hnp
    exact hn (Nat.factorization_eq_zero_of_non_prime N hnp)
  constructor
  · unfold blockCapacity
    apply Finset.prod_ne_zero_iff.mpr
    intro p h
    exact pow_ne_zero _ (hp p h).ne_zero
  · exact Nat.prod_pow_factorization_eq_self hp

end Brocard.OddCapacity
