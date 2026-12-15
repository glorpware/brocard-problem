import Mathlib

/-!
Claim B8.152. A sparse side has small total block weight on a band
with bounded exponents, by either the count of primes or their
total logarithm. The resulting signed excess loses twice this cost.

Uncompiled draft. The selector, logarithmic widths, uniform errors
and exceptional count are separate from this finite inequality.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

theorem sparse_band_count {ι : Type*} (s : Finset ι) (e w : ι → ℝ)
    {J L W : ℝ} (hj : 0 ≤ J)
    (he : ∀ i ∈ s, e i ≤ J) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hu : ∀ i ∈ s, w i ≤ L) :
    W - 2 * (J * (s.card * L)) ≤ W - 2 * (J * ∑ i ∈ s, w i) ∧
    W - 2 * (J * ∑ i ∈ s, w i) ≤ W - 2 * ∑ i ∈ s, e i * w i := by
  have hlog : (∑ i ∈ s, w i) ≤ (s.card : ℝ) * L := by
    simpa only [sum_const, nsmul_eq_mul] using
      (sum_le_sum hu : (∑ i ∈ s, w i) ≤ ∑ _i ∈ s, L)
  have hblock : (∑ i ∈ s, e i * w i) ≤ J * ∑ i ∈ s, w i := by
    rw [mul_sum]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (he i hi) (hw i hi)
  exact ⟨by linarith only [mul_le_mul_of_nonneg_left hlog hj], by linarith only [hblock]⟩

end Brocard.Draft.Support
