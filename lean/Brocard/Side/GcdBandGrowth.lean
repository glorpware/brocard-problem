import Mathlib

/-!
Claim N4.13: an auxiliary scalar inequality for the odd-prime cutoff in the
factorial gcd spectrum.

Status: draft, unbuilt. The pinned Lean toolchain was unavailable in the research
environment on 2026-12-09. This source contains no admitted steps, but it has not
been compiled or subjected to an axiom audit. It does not formalize the complete
gcd spectrum, the valuation reduction, or the resulting cutoff theorem.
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
