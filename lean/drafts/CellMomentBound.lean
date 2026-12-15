import Mathlib

/-!
Claim C10.52. Bounds on the signed lag coefficients give S − J ≤ U b
for the mass, absolute moment and diagonal of an autocorrelation.

Uncompiled draft. Uses the cell identities, the moment inequality and the
nonnegative quadratic form on the extended grid as inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset

/-- The zero shift is separated so its coefficient can use the equality U − h d₀ = h. -/
theorem cell_moment_bound {ι : Type*} (s : Finset ι) (C d w : ι → ℝ)
    {h U c d₀ b S J : ℝ} (hh : 0 < h) (hU : h < U) (hdiag : d₀ = U / h - 1)
    (hradius : ∀ k ∈ s, |1 + d k| ≤ h * w k)
    (hc : c ≤ b) (hmass : S = h * (c + ∑ k ∈ s, C k))
    (hmoment : h ^ 2 * (∑ k ∈ s, w k * |C k|) ≤ J)
    (hpos : 0 ≤ d₀ * c + ∑ k ∈ s, d k * C k) :
    S - J ≤ U * b := by
  have hterm (k : ι) (hk : k ∈ s) :
      C k + d k * C k ≤ h * (w k * |C k|) := by
    calc
      _ = (1 + d k) * C k := by ring
      _ ≤ |(1 + d k) * C k| := le_abs_self _
      _ = |1 + d k| * |C k| := abs_mul _ _
      _ ≤ h * w k * |C k| :=
        mul_le_mul_of_nonneg_right (hradius k hk) (abs_nonneg _)
      _ = _ := mul_assoc _ _ _
  have hsum := sum_le_sum hterm
  rw [sum_add_distrib, ← mul_sum] at hsum
  have hd : h * d₀ = U - h := by
    rw [hdiag]
    field_simp
    <;> ring
  have hmain : h * (d₀ * c) = (U - h) * c := by rw [← mul_assoc, hd]
  rw [hmass]
  nlinarith only [hmoment, hmain, mul_le_mul_of_nonneg_left hsum hh.le,
    mul_nonneg hh.le hpos, mul_le_mul_of_nonneg_left hc (hh.trans hU).le]

end Brocard.Draft.Kernel
