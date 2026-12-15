import Mathlib

/-!
Claim B8.124. The weight at the cap is between the means of
the following and preceding groups, including the cap itself in
the preceding group.

Uncompiled draft. Indices start at zero, so rank r has index r-1.
The estimates use sums instead of averages. Taking limits of the
normalized tails remains in the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem cap_slope (w : ℕ → ℝ) (hw : Antitone w) {j r L : ℕ}
    (hr : j ≤ r) (hL : r + j ≤ L) :
    (∑ i ∈ Ico r L, w i) - (∑ i ∈ Ico (r + j) L, w i) ≤
        (j : ℝ) * w (r - 1) ∧
    (j : ℝ) * w (r - 1) ≤
        (∑ i ∈ Ico (r - j) L, w i) - (∑ i ∈ Ico r L, w i) := by
  have hl := sum_Ico_consecutive w (Nat.sub_le r j) (show r ≤ L by omega)
  have hu := sum_Ico_consecutive w (show r ≤ r + j by omega) hL
  have ha : (∑ i ∈ Ico r (r + j), w i) ≤ ∑ _i ∈ Ico r (r + j), w (r - 1) := by
    apply sum_le_sum
    intro i hi
    exact hw ((Nat.sub_le r 1).trans (mem_Ico.mp hi).1)
  have hb : (∑ _i ∈ Ico (r - j) r, w (r - 1)) ≤ ∑ i ∈ Ico (r - j) r, w i := by
    apply sum_le_sum
    intro i hi
    exact hw (by have := (mem_Ico.mp hi).2; omega)
  rw [sum_const, Nat.card_Ico, show r + j - r = j by omega, nsmul_eq_mul] at ha
  rw [sum_const, Nat.card_Ico, show r - (r - j) = j by omega, nsmul_eq_mul] at hb
  exact ⟨by linarith only [ha, hu], by linarith only [hb, hl]⟩

end Brocard.Draft.Support
