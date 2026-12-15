import Mathlib

/-!
Claim A4.77. Equality after replacing the moduli by the fourth-power
quotients would force a relative difference at least c / b, with
b⁴ dividing d h³. Here a/b in lowest terms is B j³ / (A h³).

Uncompiled draft of the denominator and separation estimates in this
equality case. The first ratio Y is ((1-c)/(1-c'))⁴.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

theorem fourth_power_separation {a b P Q : ℕ} {c c' : ℝ}
    (hab : a < b) (hcop : a.Coprime b) (he : P * b ^ 4 = Q * a ^ 4)
    (hc' : 0 ≤ c') (hcc : c' < c) (hc : c < 1)
    (hr : c' / c = ((a : ℝ) / b) ^ 4) :
    b ^ 4 ∣ Q ∧ c / b ≤ 1 - ((1 - c) / (1 - c')) ^ 4 := by
  constructor
  · apply (hcop.symm.pow 4 4).dvd_of_dvd_mul_right
    rw [← he]
    exact dvd_mul_left _ _
  have hb : 0 < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have h₀ : (a : ℝ) + 1 ≤ b := by exact_mod_cast (show a + 1 ≤ b by omega)
  have hg : (a : ℝ) / b + 1 / b ≤ 1 := by
    rw [← add_div, div_le_iff₀ hb]
    linarith
  have h₁ : (a : ℝ) / b ≤ 1 := by linarith [one_div_pos.mpr hb]
  have hi := pow_le_of_le_one (show 0 ≤ (a : ℝ) / b by positivity)
    h₁ (by norm_num : (4 : ℕ) ≠ 0)
  have h₂ : c / b ≤ c - c' := by
    have hp : 0 < c := hc'.trans_lt hcc
    have ht : c' / c + 1 / b ≤ 1 := by rw [hr]; linarith
    have hm := mul_le_mul_of_nonneg_right ht hp.le
    rw [add_mul, div_mul_cancel₀ _ hp.ne', one_div, inv_mul_eq_div] at hm
    linarith
  have hx : 0 < 1 - c := by linarith
  have hy : 0 < 1 - c' := by linarith
  have h₃ : (1 - c) / (1 - c') ≤ 1 - (c - c') := by
    rw [div_le_iff₀ hy]
    nlinarith only [mul_nonneg hc' (sub_nonneg.mpr hcc.le)]
  have h₄ := pow_le_of_le_one (div_pos hx hy).le
    (show (1 - c) / (1 - c') ≤ 1 by linarith) (by norm_num : (4 : ℕ) ≠ 0)
  linarith only [h₂, h₃, h₄]

end Brocard.Draft.UnitHeight.Exchange
