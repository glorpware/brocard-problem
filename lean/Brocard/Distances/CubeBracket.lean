import Mathlib

/-!
Claim M1.1: no cube is closer to F than the nearer of z³ and (z+1)³.
-/

namespace Brocard.CubeMinimum

/-- Consecutive cubes give a lower bound on the distance to every integer cube. -/
theorem bracket_bound {F z : ℤ} (m : ℤ) :
    min (F - z ^ 3) ((z + 1) ^ 3 - F) ≤ |F - m ^ 3| := by
  have ho : Odd (3 : ℕ) := ⟨1, rfl⟩
  by_cases h : m ≤ z
  · have hpow := ho.pow_le_pow.mpr h
    exact (min_le_left _ _).trans ((sub_le_sub_left hpow F).trans (le_abs_self _))
  · have hpow := ho.pow_le_pow.mpr (show z + 1 ≤ m by omega)
    have hdist := neg_le_abs (F - m ^ 3)
    exact (min_le_right _ _).trans (by linarith)

end Brocard.CubeMinimum
