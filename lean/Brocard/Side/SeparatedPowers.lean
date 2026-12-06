import Mathlib
import Brocard.Side.PowerGap

/-!
Claim N2.2: distinct (r+1)-th powers of nonnegative integers differ by at least max^r.
-/

namespace Brocard.RatioGap

theorem separated_powers {u v : ℤ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hne : u ≠ v) (r : ℕ) :
    max u v ^ r ≤ |u ^ (r+1) - v ^ (r+1)| := by
  rcases lt_or_gt_of_ne hne with h | h
  · rw [max_eq_right h.le, abs_sub_comm]
    exact (gap_of_lt hu h r).trans (le_abs_self _)
  · rw [max_eq_left h.le]
    exact (gap_of_lt hv h r).trans (le_abs_self _)

end Brocard.RatioGap
