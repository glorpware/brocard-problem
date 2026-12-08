import Mathlib

/-!
Claim T2.3. A square one above a nonzero cube times a coefficient
gives a representation of twice that coefficient as a sum of rational cubes.
-/

namespace Brocard

theorem double_coefficient_cube_sum (m d u : ℚ) (hu : u ≠ 0)
    (h : m ^ 2 - 1 = d * u ^ 3) :
    ∃ a b : ℚ, a ^ 3 + b ^ 3 = 2 * d := by
  let s := 9 * (m ^ 2 - 1)
  let t := m ^ 3 - 9 * m
  let den := 3 * u * (m ^ 2 + 3)
  have hden : den ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) hu) (by positivity)
  refine ⟨(s + t) / den, (s - t) / den, ?_⟩
  rw [div_pow, div_pow, ← add_div]
  apply (div_eq_iff (pow_ne_zero 3 hden)).2
  calc
    (s + t) ^ 3 + (s - t) ^ 3 = 54 * (m ^ 2 - 1) * (m ^ 2 + 3) ^ 3 := by
      dsimp [s, t]
      ring
    _ = 2 * d * den ^ 3 := by rw [h]; dsimp [den]; ring

end Brocard
