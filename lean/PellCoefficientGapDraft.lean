import Mathlib

/-!
Unbuilt draft accompanying the 2026-12-11 Brown counting continuation.
Only the elementary engineered-Pell obstruction is stated here, not
minimality in the Pell group, the analytic estimates or the count.
-/

namespace Brocard.PackingContinuation

theorem engineered_pell_identity (t q : ℤ) :
    (t * q ^ 2 + 1)^2 - ((t * q)^2 + 2*t) * q^2 = 1 := by
  ring

theorem engineered_pell_bracket {t q y : ℤ}
    (ht : 0 < t) (hy : 0 < y) (hyq : y < q) :
    (t*q*y)^2 < ((t*q)^2 + 2*t)*y^2 + 1 ∧
    ((t*q)^2 + 2*t)*y^2 + 1 < (t*q*y+1)^2 := by
  constructor
  · have h : 0 ≤ t * y^2 := mul_nonneg ht.le (sq_nonneg y)
    nlinarith only [h]
  · have h : 0 < 2*t*y*(q-y) :=
      mul_pos (mul_pos (mul_pos (by norm_num : (0 : ℤ) < 2) ht) hy)
        (sub_pos.mpr hyq)
    nlinarith only [h]

end Brocard.PackingContinuation
