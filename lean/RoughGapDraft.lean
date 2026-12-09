import Mathlib

/-!
Standalone, uncompiled scalar draft for J8.21 and J8.23.
This records only the capacity arithmetic, not the analytic, norm
counting, or density arguments. Not imported by Brocard.lean.
-/

namespace Brocard.RoughGapDraft

theorem two_large_losses_impossible {s eta a b : ℝ}
    (heta : 2 * eta < s)
    (ha : s - eta ≤ a) (hb : s - eta ≤ b)
    (hs : a + b ≤ s) : False := by
  linarith

theorem quadratic_region {c rm rd s : ℝ}
    (hs : s = rm + rd - 2 * c) :
    rd < 3 * s ↔ 6 * c < 3 * rm + 2 * rd := by
  constructor <;> intro h <;> linarith

theorem base_width_of_gap_width {c A s u v : ℝ}
    (hA : 0 ≤ A) (hu : u = c - A)
    (hv : v = c + A + s) (h : v < 3 * s) :
    u < 2 * s := by
  linarith

end Brocard.RoughGapDraft
