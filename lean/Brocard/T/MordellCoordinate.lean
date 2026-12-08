import Mathlib

/-!
Claim T2.1. An integral point at the prescribed first coordinate on a
Mordell curve detects whether one plus a cube times its coefficient is a square.
-/

namespace Brocard

theorem mordell_prescribed_coordinate (d u : ℤ) (hd : d ≠ 0) :
    (∃ m : ℤ, m ^ 2 = d * u ^ 3 + 1) ↔
    ∃ y : ℤ, y ^ 2 = (d * u) ^ 3 + d ^ 2 := by
  constructor
  · rintro ⟨m, hm⟩
    refine ⟨d * m, ?_⟩
    calc
      (d * m) ^ 2 = d ^ 2 * m ^ 2 := mul_pow _ _ _
      _ = (d * u) ^ 3 + d ^ 2 := by rw [hm]; ring
  · rintro ⟨y, hy⟩
    have hprod : y ^ 2 = d ^ 2 * (d * u ^ 3 + 1) := by rw [hy]; ring
    obtain ⟨m, rfl⟩ := (Int.pow_dvd_pow_iff two_ne_zero).mp ⟨_, hprod⟩
    refine ⟨m, ?_⟩
    rw [mul_pow] at hprod
    exact mul_left_cancel₀ (pow_ne_zero 2 hd) hprod

end Brocard
