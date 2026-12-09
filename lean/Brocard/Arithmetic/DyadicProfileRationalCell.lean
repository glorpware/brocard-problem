import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Claim A11.9: exact endpoint conversion for a quotient cell. -/

namespace Brocard.Dyadic

/-- The exact quotient cell has an open lower and a closed upper endpoint.
This translation is the finite arithmetic interface for a prime-interval theorem. -/
theorem quotient_cell_iff_rational_interval (T j p : ℕ) (hj : 0 < j) :
    (j * p ≤ T ∧ T < (j + 1) * p) ↔
      (T : ℚ) / (j + 1) < p ∧ (p : ℚ) ≤ (T : ℚ) / j := by
  have hjq : (0 : ℚ) < j := by exact_mod_cast hj
  have hj1q : (0 : ℚ) < j + 1 := by positivity
  constructor
  · rintro ⟨hl, hu⟩
    constructor
    · apply (div_lt_iff₀ hj1q).mpr
      exact_mod_cast (show T < p * (j + 1) by simpa only [Nat.mul_comm] using hu)
    · apply (le_div_iff₀ hjq).mpr
      exact_mod_cast (show p * j ≤ T by simpa only [Nat.mul_comm] using hl)
  · rintro ⟨hl, hu⟩
    have hlu := (div_lt_iff₀ hj1q).mp hl
    have huu := (le_div_iff₀ hjq).mp hu
    constructor
    · have : p * j ≤ T := by exact_mod_cast huu
      simpa only [Nat.mul_comm] using this
    · have : T < p * (j + 1) := by exact_mod_cast hlu
      simpa only [Nat.mul_comm] using this

end Brocard.Dyadic
