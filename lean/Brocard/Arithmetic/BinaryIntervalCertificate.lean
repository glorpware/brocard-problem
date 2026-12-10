import Mathlib

/-!
# Binary interval certificate: one dual coordinate

Claim R3.43.

Unbuilt draft for the R3 binary interval investigation, 2026-12-10.
The repository pins Lean 4.24.0 and Mathlib
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. Neither Lean nor the pinned
Mathlib build is available in this research environment. This source has not
been compiled or axiom-audited and does not establish a formalized claim.

The theorem below is only the arithmetic core of the written certificate.
The coefficients `b i` are binary; `z` is an unrestricted integer satisfying
its stated height bound. If a column pairing is a multiple of `T` and its
entire binary support interval lies strictly between `-T` and `T`, that
pairing is zero. Applying this result to every inverse-basis column is a
separate argument. CRT membership, factorial heights, matrix inversion, and
the concrete computational certificates are not formalized in this file.

No abc hypothesis is used.
-/

namespace Brocard

/-- A multiple of the modulus in a strict binary support interval is zero. -/
theorem binaryIntervalMultiple_eq_zero
    {ι : Type*} (s : Finset ι) (b c : ι → ℤ) (z t L T : ℤ)
    (hT : 0 < T)
    (hb : ∀ i ∈ s, b i = 0 ∨ b i = 1)
    (hz : |z| ≤ L)
    (hlo : -T < (∑ i ∈ s, min 0 (c i)) - L * |t|)
    (hhi : (∑ i ∈ s, max 0 (c i)) + L * |t| < T)
    (hdiv : T ∣ (∑ i ∈ s, b i * c i) + z * t) :
    (∑ i ∈ s, b i * c i) + z * t = 0 := by
  have hslo : (∑ i ∈ s, min 0 (c i)) ≤ ∑ i ∈ s, b i * c i := by
    apply Finset.sum_le_sum
    intro i hi
    rcases hb i hi with hzero | hone
    · simpa only [hzero, zero_mul] using (min_le_left (0 : ℤ) (c i))
    · simpa only [hone, one_mul] using (min_le_right (0 : ℤ) (c i))
  have hshi : (∑ i ∈ s, b i * c i) ≤ ∑ i ∈ s, max 0 (c i) := by
    apply Finset.sum_le_sum
    intro i hi
    rcases hb i hi with hzero | hone
    · simpa only [hzero, zero_mul] using (le_max_left (0 : ℤ) (c i))
    · simpa only [hone, one_mul] using (le_max_right (0 : ℤ) (c i))
  have hzt : |z * t| ≤ L * |t| := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right hz (abs_nonneg t)
  have hzlo : -(L * |t|) ≤ z * t := (abs_le.mp hzt).1
  have hzhi : z * t ≤ L * |t| := (abs_le.mp hzt).2
  have hlow : -T < (∑ i ∈ s, b i * c i) + z * t := by
    linarith
  have hhigh : (∑ i ∈ s, b i * c i) + z * t < T := by
    linarith
  obtain ⟨q, hq⟩ := hdiv
  have hqzero : q = 0 := by
    by_contra hqzero
    by_cases hqnegative : q < 0
    · have hqle : q ≤ -1 := by omega
      have hmul := mul_le_mul_of_nonneg_left hqle (le_of_lt hT)
      nlinarith
    · have hqge : (1 : ℤ) ≤ q := by omega
      have hmul := mul_le_mul_of_nonneg_left hqge (le_of_lt hT)
      nlinarith
  simpa only [hqzero, mul_zero] using hq

end Brocard
