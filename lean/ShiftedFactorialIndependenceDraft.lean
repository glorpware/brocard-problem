/-!
Draft arithmetic core accompanying W1.1 and W1.2.
Standalone: not imported by Brocard.lean. Not built or audited in this session.
-/
import Mathlib

namespace Brocard.ShiftedFactorialIndependenceDraft

theorem common_dvd_iff_tail {g a b r : ℤ}
    (h : b = r * a - (r - 1)) :
    (g ∣ a ∧ g ∣ b) ↔ (g ∣ a ∧ g ∣ (r - 1)) := by
  constructor
  · rintro ⟨ha, hb⟩
    refine ⟨ha, ?_⟩
    have hm : g ∣ r * a := dvd_mul_of_dvd_right ha r
    have hs : g ∣ r * a - b := dvd_sub hm hb
    convert hs using 1 <;> linarith
  · rintro ⟨ha, hr⟩
    refine ⟨ha, ?_⟩
    rw [h]
    exact dvd_sub (dvd_mul_of_dvd_right ha r) hr

theorem common_factor_height {a r g : ℝ}
    (hg : 1 ≤ g) (ha : g ≤ a) (hr : g + 1 ≤ r) :
    g ^ 2 ≤ (a - 1) * r + 1 := by
  have h1 := mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ r by linarith)
  have h2 := mul_nonneg (show 0 ≤ g - 1 by linarith) (sub_nonneg.mpr hr)
  nlinarith

end Brocard.ShiftedFactorialIndependenceDraft
