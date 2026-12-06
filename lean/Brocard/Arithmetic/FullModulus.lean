import Mathlib

/-!
Claim A4.1: for integers a ≥ 1 and b ≥ 2, if a·b divides b − a − 1 then b = a + 1.
So a split of N = a·b that passes the congruence modulo all of N is an exact solution.
-/

namespace Brocard

theorem full_modulus_exact {a b : ℤ} (ha : 1 ≤ a) (hb : 2 ≤ b)
    (h : a * b ∣ b - a - 1) : b = a + 1 := by
  have hlo : -(a * b) < b - a - 1 := by
    have hh : 0 < (a + 1) * (b - 1) := mul_pos (by omega) (by omega)
    nlinarith only [hh]
  have hhi : b - a - 1 < a * b := by
    have hh : 0 ≤ (a - 1) * b := mul_nonneg (by omega) (by omega)
    nlinarith only [hh, ha]
  have hzero : b - a - 1 = 0 :=
    Int.eq_zero_of_abs_lt_dvd h (abs_lt.mpr ⟨hlo, hhi⟩)
  omega

end Brocard
