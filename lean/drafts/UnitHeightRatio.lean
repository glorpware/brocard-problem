import Mathlib

/-!
Claim A4.76. The first ratio d h³ K⁴ / (p j³ L⁴) is eventually
strictly below one, with a relative difference of order at most
h j / (K L min(K,L)).

Uncompiled draft. Here x = h j / (K L²), y = h j / (K² L).
The exact combined logarithm and small error bounds are inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

private theorem upper_log {x : ℝ} (hx : 0 < x) (hu : x < 1 / 2) :
    x / 2 ≤ log (1 + x) ∧ log (1 + x) ≤ x := by
  have hp : 0 < 1 + x := by linarith
  have h := log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [log_inv] at h
  have hl : (1 + x)⁻¹ ≤ 1 - x / 2 := by
    rw [← one_div, div_le_iff₀ hp]
    nlinarith
  constructor
  · linarith
  · linarith [log_le_sub_one_of_pos hp]

private theorem lower_log {y : ℝ} (hy : 0 < y) (hu : y < 1 / 2) :
    -(2 * y) ≤ log (1 - y) ∧ log (1 - y) ≤ -y := by
  have hp : 0 < 1 - y := by linarith
  have h := log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [log_inv] at h
  have hl : (1 - y)⁻¹ ≤ 1 + 2 * y := by
    rw [← one_div, div_le_iff₀ hp]
    nlinarith
  constructor
  · linarith
  · linarith [log_le_sub_one_of_pos hp]

/-- The bound on the signed difference also rules out an exact equality. -/
theorem first_relative_difference {x y α η Y : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hu : max x y < 1 / 2)
    (hα : |α| ≤ max x y / 4) (hη : -(max x y / 4) ≤ η) (he : η ≤ 0)
    (hp : 0 < Y) (hY : log Y = α - log (1 + x) + log (1 - y) + η) :
    0 < 1 - Y ∧ 1 - Y ≤ 4 * max x y := by
  have hx' := le_max_left x y
  have hy' := le_max_right x y
  obtain ⟨h₁, h₂⟩ := upper_log hx (hx'.trans_lt hu)
  obtain ⟨h₃, h₄⟩ := lower_log hy (hy'.trans_lt hu)
  obtain ⟨ha, hb⟩ := abs_le.mp hα
  have hh : max x y ≤ x + y := max_le (by linarith) (by linarith)
  have hn : log Y < 0 := by linarith
  exact ⟨sub_pos.mpr ((log_neg_iff hp).mp hn), by linarith [log_le_sub_one_of_pos hp]⟩

end Brocard.Draft.UnitHeight.Exchange
