import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.RingTheory.Radical.NatInt
import Mathlib.Tactic

/-! Claim E1.26. Excess prime powers in a product of consecutive integers. -/

namespace Brocard

open UniqueFactorizationMonoid

/-- An abc bound on 1+a gives a height-free budget for the valuation mass
left after removing one copy of every prime dividing a(a+1). -/
theorem adjacent_radical_excess (a : ℕ) (K ε : ℝ)
    (h : (a : ℝ) + 1 ≤ K * ((radical (a * (a + 1)) : ℕ) : ℝ) ^ (1 + ε)) :
    (a : ℝ) * (a + 1) / ((radical (a * (a + 1)) : ℕ) : ℝ) <
      K ^ 2 * ((radical (a * (a + 1)) : ℕ) : ℝ) ^ (1 + 2 * ε) := by
  let R : ℝ := ((radical (a * (a + 1)) : ℕ) : ℝ)
  have hR : 0 < R := by
    dsimp [R]
    exact_mod_cast Nat.radical_pos _
  change (a : ℝ) + 1 ≤ K * R ^ (1 + ε) at h
  change (a : ℝ) * (a + 1) / R < K ^ 2 * R ^ (1 + 2 * ε)
  calc
    (a : ℝ) * (a + 1) / R < (a + 1) ^ 2 / R := by
      apply (div_lt_div_iff_of_pos_right hR).mpr
      have ha : 0 ≤ (a : ℝ) := Nat.cast_nonneg _
      nlinarith
    _ ≤ (K * R ^ (1 + ε)) ^ 2 / R := by
      exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (by positivity) h 2) hR.le
    _ = K ^ 2 * R ^ (1 + 2 * ε) := by
      rw [div_eq_iff hR.ne', mul_pow, ← Real.rpow_natCast (R ^ (1 + ε)) 2, ← Real.rpow_mul hR.le,
        mul_assoc, ← Real.rpow_add_one hR.ne']
      congr 2
      norm_num
      ring

end Brocard
