import Mathlib

/-!
Claim R3.43. A multiple of T inside the strict binary support interval (−T,T) is zero. R3.40 applies this scalar lemma to inverse-basis columns in the CRT certificate.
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
