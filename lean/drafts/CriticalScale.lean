import Mathlib

/-!
Claim E3.124. At the exponent β = 2 - √3 the shift from
r L to r L + z gives the linear term 2β z with an explicit
quadratic remainder. The two logarithmic powers agree.

Uncompiled draft. The shift is z = e (l - log l)/2. The supply
of regular primes, the rank estimate and its interpretation on
the two signs are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Real

theorem critical_scale (L z : ℝ) (hl : 0 < L) (hz : 0 ≤ z) :
    let r := (√3 - 1) / 2
    let β := 2 - √3
    let e := 1 + √3 / 3
    let X := r * L + z
    L * X / (L + X) = β * L + 2 * β * z - 2 * β * z ^ 2 / (L + X) ∧
      e * β = 2 - e := by
  dsimp only
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have hb : (1 : ℝ) ≤ √3 := by
    nlinarith only [hs, Real.sqrt_nonneg 3]
  have hden : 0 < L + ((√3 - 1) / 2 * L + z) := by
    have hpos := mul_nonneg (div_nonneg (sub_nonneg.mpr hb)
      (by norm_num : (0 : ℝ) ≤ 2)) hl.le
    linarith only [hl, hz, hpos]
  constructor
  · rw [eq_sub_iff_add_eq, ← add_div, div_eq_iff hden.ne']
    linarith only [congrArg (fun a : ℝ => a * (L ^ 2 / 2 + z * L)) hs]
  · linarith only [hs]

end Brocard.Draft.CrossResidue
