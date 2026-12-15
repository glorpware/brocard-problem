import Mathlib

/-!
Claims E3.121 and E3.122. Moving a cutoff from n^r to c n^r
with 0 < c ≤ 1 lowers the logarithm of the rank scale by at
most -log c. The two selector exponents follow by substitution.

Uncompiled draft. X is the logarithm of the shifted cutoff,
L is log n and d is log c. This is the exact finite comparison.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

theorem shifted_cutoff {L X r d : ℝ} (hl : 0 < L) (hr : 0 ≤ r)
    (hx : 0 ≤ X) (hd : d ≤ 0) (hs : X = r * L + d) :
    r / (1 + r) * L + d ≤ L * X / (L + X) ∧ L * X / (L + X) ≤ r / (1 + r) * L := by
  have ht : 0 < (1 + r) * (L + X) := by positivity
  have h₁ : 0 ≤ L / ((1 + r) * (L + X)) := by positivity
  have h₂ : L / ((1 + r) * (L + X)) ≤ 1 := by
    apply (div_le_one ht).mpr
    linarith only [hx, mul_nonneg hr (add_nonneg hl.le hx)]
  have he : L * X / (L + X) = r / (1 + r) * L + d * (L / ((1 + r) * (L + X))) := by
    have ha : 0 < 1 + r := by positivity
    have hb : 0 < L + X := by positivity
    field_simp
    <;> rw [hs]
    <;> ring
  rw [he]
  constructor
  · linarith only [mul_le_mul_of_nonpos_left h₂ hd]
  · exact add_le_of_nonpos_right (mul_nonpos_of_nonpos_of_nonneg hd h₁)

theorem selector_exponent {α : ℝ} (ha : 1 / 2 < α) :
    (1 - 1 / (2 * α)) / (1 + (1 - 1 / (2 * α))) =
      (2 * α - 1) / (4 * α - 1) := by
  have hp : 0 < 2 * α := by linarith
  have hq : 0 < 4 * α - 1 := by linarith
  have hr : 0 < 1 - 1 / (2 * α) := sub_pos.mpr ((div_lt_one hp).mpr (by linarith))
  have hs : 0 < 1 + (1 - 1 / (2 * α)) := by linarith
  rw [div_eq_div_iff hs.ne' hq.ne']
  field_simp <;> ring

end Brocard.Draft.CrossResidue
