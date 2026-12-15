import Mathlib

/-!
Claim A4.74. In the range 16 < R ≤ 512 the two fourth-power
congruences are inconsistent with the size bounds and K ≠ L.

Uncompiled draft of the finite comparisons. The passage to J = 2 or 3,
the strict lower bound for S and the dimensionless inequalities for the
case h j > 1 are supplied by the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

private theorem divisor_thirty_one {n : ℤ} (hn : 2 < n) (hd : n ∣ 31) : n = 31 := by
  have hp : Nat.Prime 31 := by norm_num
  have hd' : n.natAbs ∣ 31 := Int.natAbs_dvd_natAbs.mpr hd
  have := hp.eq_one_or_self_of_dvd _ hd'
  omega

private theorem mixed_impossible {L p : ℤ} (hL : 2 < L) (hp : 1 ≤ p) (hp' : p ≤ 2)
    (hd : L ∣ 2 - p ^ 2) : False := by
  have h₁ : 2 - p ^ 2 ≠ 0 := by interval_cases p <;> norm_num
  exact h₁ (Int.eq_zero_of_abs_lt_dvd hd (abs_lt.mpr (by
    constructor <;> nlinarith)))

/-- If h j > 1, the cubic bound gives p h, d j ≤ 2.
The lower bound for T then gives K, L > 2. -/
theorem small_nonunit_inputs {K L h j p d : ℤ} (hK : 2 < K) (hL : 2 < L)
    (hne : K ≠ L) (hh : 1 ≤ h) (hj : 1 ≤ j) (hp : 1 ≤ p) (hd : 1 ≤ d)
    (hne₁ : 1 < h * j) (hph : p * h ≤ 2) (hdj : d * j ≤ 2)
    (hdiv : K ∣ h * j ^ 4 - p * d ^ 2) (jdiv : L ∣ j * h ^ 4 - p ^ 2 * d) :
    False := by
  have hh' : h ≤ 2 := by nlinarith
  have hj' : j ≤ 2 := by nlinarith
  have hp' : p ≤ 2 := by nlinarith
  have hd' : d ≤ 2 := by nlinarith
  rcases (show h = 1 ∨ h = 2 by omega) with rfl | rfl
  · have he : j = 2 := by linarith
    subst j
    have he : d = 1 := by linarith
    subst d
    apply mixed_impossible hL hp hp'
    simpa using jdiv
  · have he : p = 1 := by linarith
    subst p
    rcases (show j = 1 ∨ j = 2 by omega) with rfl | rfl
    · apply mixed_impossible hK hd hd'
      simpa using hdiv
    · have he : d = 1 := by linarith
      subst d
      norm_num at hdiv jdiv
      exact hne ((divisor_thirty_one hK hdiv).trans (divisor_thirty_one hL jdiv).symm)

private theorem unit_divisor_bound {K p d J : ℤ} (hp : 1 ≤ p) (hd : 1 ≤ d)
    (hJ : J = max p d) (h₂ : 2 ≤ J) (hk : K ∣ 1 - p * d ^ 2) : K ≤ J ^ 3 - 1 := by
  have ha : p ≤ J := by rw [hJ]; exact le_max_left _ _
  have hb : d ≤ J := by rw [hJ]; exact le_max_right _ _
  have hc : J ≤ p * d ^ 2 := by
    rw [hJ]
    apply max_le
    · exact le_mul_of_one_le_right (by omega) (one_le_pow₀ hd)
    · exact (show d ≤ d ^ 2 by nlinarith).trans (le_mul_of_one_le_left (sq_nonneg _) hp)
  have ht : K ∣ p * d ^ 2 - 1 := by simpa only [neg_sub] using (dvd_neg.mpr hk)
  apply (Int.le_of_dvd (by omega) ht).trans
  have hu : p * d ^ 2 ≤ J * J ^ 2 :=
    mul_le_mul ha (pow_le_pow_left₀ (by omega) hb 2) (sq_nonneg _) (by omega)
  linarith

/-- For h = j = 1, the congruences give the upper bound on S = K L. -/
theorem small_unit_inputs {K L p d J : ℤ} (hK : 2 ≤ K) (hL : 2 ≤ L)
    (hp : 1 ≤ p) (hd : 1 ≤ d) (hJ : J = max p d) (h₂ : 2 ≤ J)
    (hdiv : K ∣ 1 - p * d ^ 2) (jdiv : L ∣ 1 - p ^ 2 * d) :
    K * L ≤ (J ^ 3 - 1) ^ 2 := by
  have h₁ := unit_divisor_bound hp hd hJ h₂ hdiv
  have h₂' := unit_divisor_bound hd hp (hJ.trans (max_comm _ _)) h₂
    (show L ∣ 1 - d * p ^ 2 by rwa [mul_comm d])
  rw [sq]
  exact mul_le_mul h₁ h₂' (by omega) (by omega)

/-- The opposite comparison after taking seventh powers, at both possible J. -/
theorem small_unit_comparison {J : ℤ} (hl : 2 ≤ J) (hu : J ≤ 3) :
    ((201 : ℚ) / 200) ^ 12 * ((J : ℚ) ^ 3 - 1) ^ 14 < ((J : ℚ) - 1 / 16) ^ 43 := by
  interval_cases J <;> norm_num

end Brocard.Draft.UnitHeight.Exchange
