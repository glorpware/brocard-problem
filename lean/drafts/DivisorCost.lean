import Mathlib

/-!
Claim E3.114. After grouping by the original coefficient index n,
the nested divisor conditions cost at most two more copies of
the maximal weighted divisor sum.

Uncompiled draft. The weights can be any nonnegative function.
Apply this with f d = d^(-ρ) and ∑ ‖a n‖² = 1.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Finset

theorem divisor_cost (S : Finset ℕ) (a : ℕ → ℂ) (f : ℕ → ℝ)
    (hf : ∀ d, 0 ≤ f d) (hn : ∀ n ∈ S, n ≠ 0) {D : ℝ}
    (hd : ∀ n ∈ S, ∑ c ∈ n.divisors, f c ≤ D) :
    (∑ n ∈ S, ‖a n‖ ^ 2 * ∑ d ∈ n.divisors,
      f d * ∑ c ∈ (n / d).divisors, f c) ≤
        (∑ n ∈ S, ‖a n‖ ^ 2) * D ^ 2 := by
  rw [sum_mul]
  refine sum_le_sum fun n h => mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
  have hpos : 0 ≤ ∑ c ∈ n.divisors, f c := sum_nonneg fun c _ => hf c
  calc
    _ ≤ ∑ d ∈ n.divisors, f d * ∑ c ∈ n.divisors, f c := by
      refine sum_le_sum fun d hdiv => mul_le_mul_of_nonneg_left ?_ (hf d)
      have hu := Nat.divisors_subset_of_dvd (hn n h)
        (Nat.div_dvd_of_dvd (Nat.dvd_of_mem_divisors hdiv))
      exact sum_le_sum_of_subset_of_nonneg hu (fun c _ _ => hf c)
    _ = (∑ c ∈ n.divisors, f c) ^ 2 := by rw [← sum_mul, pow_two]
    _ ≤ _ := pow_le_pow_left₀ hpos (hd n h) 2

end Brocard.Draft.QuadraticSieve
