import Mathlib

/-!
Claim I4.25. Smoothing a window using a probability measure supported
within ε brackets the original strict and weak windows between the
smoothed ones of radii h−2ε and h+2ε.

Uncompiled draft. This is the endpoint comparison, independent of
the Fourier estimates for the two smoothed counts.
-/

set_option autoImplicit false

namespace Brocard.Draft.ProductSums

open MeasureTheory

/-- The argument x already includes the shift by the center. -/
theorem window_bounds (μ : Measure ℝ) [IsProbabilityMeasure μ] {ε : ℝ}
    (he : 0 < ε) (hs : ∀ᵐ y ∂μ, |y| ≤ ε) (x h : ℝ) :
    μ.real {y | |x - y| ≤ h - 2 * ε} ≤ (if |x| < h then (1 : ℝ) else 0) ∧
    (if |x| ≤ h then (1 : ℝ) else 0) ≤ μ.real {y | |x - y| ≤ h + 2 * ε} := by
  constructor
  · split
    · exact measureReal_le_one
    · rename_i hx
      have ha : {y | |x - y| ≤ h - 2 * ε} =ᵐ[μ] (∅ : Set ℝ) := by
        filter_upwards [hs] with y hy
        have hl : h - 2 * ε < |x - y| := by
          have ht := abs_add_le (x - y) y
          rw [sub_add_cancel] at ht
          linarith only [ht, hy, he, not_lt.mp hx]
        exact eq_false hl.not_ge
      rw [Measure.real, measure_congr ha]
      simp
  · split
    · rename_i hx
      have ha : {y | |x - y| ≤ h + 2 * ε} =ᵐ[μ] (Set.univ : Set ℝ) := by
        filter_upwards [hs] with y hy
        have hu : |x - y| ≤ h + 2 * ε := by linarith only [abs_sub x y, he, hx, hy]
        exact eq_true hu
      rw [Measure.real, measure_congr ha]
      simp
    · exact measureReal_nonneg

end Brocard.Draft.ProductSums
