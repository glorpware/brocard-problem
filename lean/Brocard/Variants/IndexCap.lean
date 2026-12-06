import Mathlib

/-!
Claim H1.17: for den > 0, a gap inequality den·n² ≤ num·A valid from n = 6 bounds n by
max(5, √(num·A/den)), with division and root rounded down.
-/

namespace Brocard.SharpBoundary

/-- A counting inequality for an offset gives an exact integer search limit. -/
theorem index_cap {n A num den : ℕ} (hd : 0 < den)
    (h : 6 ≤ n → den*n^2 ≤ num*A) :
    n ≤ max 5 ((num*A/den).sqrt) := by
  by_cases hn : 6 ≤ n
  · apply le_trans _ (Nat.le_max_right _ _)
    apply Nat.le_sqrt'.2
    exact (Nat.le_div_iff_mul_le hd).2 (by simpa [Nat.mul_comm] using h hn)
  · exact le_trans (by omega : n ≤ 5) (Nat.le_max_left _ _)

end Brocard.SharpBoundary
