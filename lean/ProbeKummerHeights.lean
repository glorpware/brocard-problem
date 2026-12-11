import Mathlib

/-! R1.36, R1.39 and R1.41. These lemmas establish the quartic identity at a
node, the telescoping correction for a local depth, the residue check at the
offsets ±2, and the sum over consecutive even offsets. -/

namespace Brocard.ProbeHeights

/-- Subtracting the signed denominator from the duplication numerator
isolates the fourth power of the distance from the node. -/
theorem quartic_at_node (U V m t : ℤ) (ht : t = 1 ∨ t = -1) :
    (U ^ 2 - V ^ 2) ^ 2 - t * (4 * U * V * (U ^ 2 + 2 * m * U * V + V ^ 2)) =
      (U - t * V) ^ 4 - 8 * (1 + t * m) * U ^ 2 * V ^ 2 := by
  rcases ht with rfl | rfl <;> ring

/-- The finite local correction for capped depth s and discriminant exponent e. -/
noncomputable def correction (e s : ℝ) : ℝ := s - s ^ 2 / e

/-- Taking one step of the folded doubling map costs twice the old depth. -/
theorem correction_step {e : ℝ} (he : 0 < e) (s : ℝ) :
    4 * correction e s - correction e (min (2 * s) (e - 2 * s)) = 2 * s := by
  rcases le_total (2 * s) (e - 2 * s) with h | h
  · rw [min_eq_left h]
    unfold correction
    field_simp [ne_of_gt he]
    ring
  · rw [min_eq_right h]
    unfold correction
    field_simp [ne_of_gt he]
    ring

/-- At the two possible factorial residues modulo 27 exactly one of
the two denominators loses its full factor of nine. -/
theorem first_double_at_three (m : ℤ) (hm : m % 27 = 1 ∨ m % 27 = 26) :
    ((4 * m + 5) % 27 = 9 ∧ (4 * m - 5) % 3 ≠ 0) ∨
    ((4 * m - 5) % 27 = 18 ∧ (4 * m + 5) % 3 ≠ 0) := by
  omega

/-- For either orientation the unsigned interior endpoints cancel. -/
theorem sum_endpoint_differences (J : ℕ → ℝ) (h : ℕ) :
    ∑ j ∈ Finset.range h, (J (2 * j + 3) - J (2 * j + 1)) =
      J (2 * h + 1) - J 1 := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [Finset.sum_range_succ, ih, Nat.mul_succ]
    ring

end Brocard.ProbeHeights

#print axioms Brocard.ProbeHeights.quartic_at_node
#print axioms Brocard.ProbeHeights.correction_step
#print axioms Brocard.ProbeHeights.first_double_at_three
#print axioms Brocard.ProbeHeights.sum_endpoint_differences
