import Mathlib

/-!
Claim B8.148, finite telescoping step. Adding the gaps at a
fixed separation in rank costs at most that separation times
the diameter of the list.

Uncompiled draft. For a list of length m+d sorted in increasing
order all the differences are nonnegative. This upper bound alone
uses only that every term lies between the two endpoints.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem rank_gap_sum (x : ℕ → ℝ) (m d : ℕ) {A B : ℝ}
    (h : ∀ i, i < m + d → A ≤ x i ∧ x i ≤ B) :
    ∑ i ∈ range m, (x (d + i) - x i) ≤ (d : ℝ) * (B - A) := by
  have hid : (∑ i ∈ range d, x i) + (∑ i ∈ range m, x (d + i)) =
      (∑ i ∈ range m, x i) + ∑ i ∈ range d, x (m + i) := by
    rw [← sum_range_add, ← sum_range_add, Nat.add_comm d m]
  have hdiff : (∑ i ∈ range d, (x (m + i) - x i)) ≤ ∑ _i ∈ range d, (B - A) := by
    apply sum_le_sum
    intro i hi
    have hi' := mem_range.mp hi
    exact sub_le_sub (h (m + i) (by omega)).2 (h i (by omega)).1
  rw [sum_const, card_range, nsmul_eq_mul, sum_sub_distrib] at hdiff
  rw [sum_sub_distrib]
  linarith only [hid, hdiff]

end Brocard.Draft.Support
