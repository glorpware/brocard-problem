import Mathlib

/-!
# Auxiliary algebra for the expanded Pell plateau investigation

This is a standalone, UNBUILT DRAFT. The pinned Lean/Lake toolchain was
unavailable in the research environment. No claim has been promoted to
`formalized`, and this file is deliberately outside the aggregate imports.

The main arguments are in `branches/A-pell-structural-plateaus.md` and
`branches/A-pell-multiprime-plateaus.md`. This file records only elementary
algebra and the two finite valuation contradictions. It does not formalize
Gras's mirror theorem, quadratic class groups, the unit lifting theorem, or
the derivation of valuations from class-number data. There are no added
axioms or proof placeholders standing in for those results.

Intended command from `lean/`:
  lake env lean PellPlateauExpansion.lean
-/

namespace Brocard.PellPlateauExpansion

/-- Rewrite the coefficient in a cube using the norm-one equation. -/
theorem cubicCoefficient (x y D : ℤ) (hnorm : x ^ 2 = 1 + D * y ^ 2) :
    3 * x ^ 2 * y + D * y ^ 3 = (3 + 4 * D * y ^ 2) * y := by
  rw [hnorm]
  ring

/-- At ramified three, the last binomial term can cancel the first. -/
theorem ramifiedCubicFactor (y a : ℤ) :
    (3 + 4 * (3 * a) * y ^ 2) * y = 3 * y * (1 + 4 * a * y ^ 2) := by
  ring

/-- At ramified five, divide the quintic coefficient by one factor of five. -/
theorem ramifiedQuinticFactor (x y a : ℤ) :
    5 * x ^ 4 * y + 10 * x ^ 2 * (5 * a) * y ^ 3 + (5 * a) ^ 2 * y ^ 5 =
      5 * (x ^ 4 * y + 10 * a * x ^ 2 * y ^ 3 + 5 * a ^ 2 * y ^ 5) := by
  ring

/-- The quotient's leading term is nonzero modulo five when x and y are units. -/
theorem ramifiedQuinticQuotient (x y a : ZMod 5) (hx : x ≠ 0) (hy : y ≠ 0) :
    x ^ 4 * y + 10 * a * x ^ 2 * y ^ 3 + 5 * a ^ 2 * y ^ 5 ≠ 0 := by
  norm_num
  exact mul_ne_zero (pow_ne_zero 4 hx) hy

/-- The exact triadic signature at n=11 admits valuation zero or at least three. -/
theorem triadicOvershootAtEleven (attained : ℕ)
    (hsignature : attained = 0 ∨ 3 ≤ attained) (htarget : attained = 2) : False := by
  omega

/-- The two exact valuation requirements at n=15 impose incompatible parity. -/
theorem rankConflictAtFifteen (k : ℕ) (htriadic : 2 ∣ k)
    (hdyadic : k % 2 = 1) : False := by
  omega

/-- The normalized quotient in the D=42 counterexample has three factors of 3. -/
theorem exceptionalRamifiedSeed :
    2 * (4 * (13 : ℕ) ^ 2 - 1) = 27 * 50 := by
  norm_num

/-- A sample exact finite mirror-order comparison: n=30, v=7 and loss=2. -/
theorem mirrorComparisonAtThirty : (3 : ℕ) ^ (7 - 2) > 4 := by
  norm_num

end Brocard.PellPlateauExpansion
