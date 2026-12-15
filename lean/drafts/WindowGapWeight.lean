import Mathlib

/-!
Claim W1.18. For H ≥ 2 the sum of a b (H+1−a−b) over positive
gaps of total span at most H is (H+3 choose 5).

Uncompiled draft. Write H = h+2, s = a+b−2 and t = a−1.
The inner sum counts a b, the outer weight counts window positions.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

private theorem weighted_choose (h k : ℕ) :
    (∑ i ∈ range (h + 1), (h + 1 - i) * (i + k).choose k) =
      (h + k + 2).choose (k + 2) := by
  induction h with
  | zero => simp
  | succ h ih =>
    have he : (∑ i ∈ range (h + 1 + 1), (h + 1 + 1 - i) * (i + k).choose k) =
        (∑ i ∈ range (h + 1), (h + 1 - i) * (i + k).choose k) +
        (∑ i ∈ range (h + 1 + 1), (i + k).choose k) := by
      rw [sum_range_succ, sum_range_succ (fun i => (i + k).choose k) (h + 1),
        ← add_assoc, ← sum_add_distrib]
      congr 1
      · refine sum_congr rfl fun i hi => ?_
        have := mem_range.mp hi
        rw [show h + 1 + 1 - i = h + 1 - i + 1 by omega, add_mul, one_mul]
      · rw [show h + 1 + 1 - (h + 1) = 1 by omega, one_mul]
    rw [he, ih, Nat.sum_range_add_choose, show h + 1 + k + 1 = h + k + 2 by omega,
      add_comm, ← Nat.choose_succ_succ' (h + k + 2) (k + 1)]
    rw [show h.succ + k + 2 = h + k + 2 + 1 by omega]

/-- Count both gap choices and all translations containing the resulting triple. -/
theorem window_gap_weight (h : ℕ) :
    (∑ s ∈ range (h + 1), (h + 1 - s) *
      ∑ t ∈ range (s + 1), (s + 1 - t) * (t + 1)) = (h + 5).choose 5 := by
  have he (s : ℕ) : (∑ t ∈ range (s + 1), (s + 1 - t) * (t + 1)) = (s + 3).choose 3 := by
    simpa only [Nat.choose_one_right] using weighted_choose s 1
  simp_rw [he]
  exact weighted_choose h 3

end Brocard.Draft.FactorialGaps
