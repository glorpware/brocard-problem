import Mathlib

/-!
Standalone draft for the third V investigation.
The pinned toolchain and audit were unavailable. These are auxiliary
algebraic statements, not formalizations of the analytic claims.
-/

namespace Brocard.VThirdDraft

theorem consecutive_quartet (n : ℤ) :
    n * (n - 1) * (n - 2) * (n - 3) =
      (n * (n - 3)) * (n * (n - 3) + 2) := by
  ring

theorem square_shift_from_factors (u v : ℤ) :
    4 * u * v + (v - u)^2 = (u + v)^2 := by
  ring

theorem eisenstein_ramified_trace (a b : ℤ) :
    (a + b) + (2 * b - a) = 3 * b := by
  ring

theorem support_product_test (w r : ℕ) (hw : 0 < w) :
    w^2 > 4 * (w * r) ↔ w > 4 * r := by
  constructor
  · intro h
    by_contra hn
    have hh : w ≤ 4 * r := le_of_not_gt hn
    nlinarith [Nat.mul_le_mul_right w hh]
  · intro h
    nlinarith [Nat.mul_lt_mul_of_pos_right h hw]

end Brocard.VThirdDraft
