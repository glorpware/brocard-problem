import Mathlib

/-!
Claim N4.13. For every natural r, (2r + 5)² ≤ 25 · 3ʳ. This is the
scalar inequality in the odd-prime cutoff for the factorial gcd spectrum.
-/

namespace Brocard.GcdSpectrum

/-- A power of three dominates the quadratic threshold after its initial value.
This is the scalar step used with `r = ceil(k / 2) - 2` in the written cutoff
argument; that substitution and its hypotheses are not part of this theorem. -/
theorem band_growth (r : ℕ) : (2 * r + 5) ^ 2 ≤ 25 * 3 ^ r := by
  induction r with
  | zero => norm_num
  | succ r ih =>
    have hstep : (2 * (r + 1) + 5) ^ 2 ≤ 3 * (2 * r + 5) ^ 2 := by
      calc
        _ ≤ (2 * (r + 1) + 5) ^ 2 + (8 * r ^ 2 + 32 * r + 26) := Nat.le_add_right _ _
        _ = _ := by ring
    calc
      (2 * (r + 1) + 5) ^ 2 ≤ 3 * (2 * r + 5) ^ 2 := hstep
      _ ≤ 3 * (25 * 3 ^ r) := Nat.mul_le_mul_left 3 ih
      _ = 25 * 3 ^ (r + 1) := by
        rw [pow_succ]
        ring

end Brocard.GcdSpectrum
