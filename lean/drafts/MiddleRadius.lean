import Mathlib

/-!
Claim B8.109. If N = h(h+1) and V > 0, an input within
(√2−1)/V of √N/V lies strictly between h/V and (h+1)/V.

Uncompiled draft. The radius is strict, including when h = 1.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

open Real

theorem inside_radius {R h V : ℝ} (hh : 1 ≤ h) (hv : 0 < V)
    (hr : |R - √(h * (h + 1)) / V| < (√2 - 1) / V) :
    h < R * V ∧ R * V < h + 1 := by
  let S := √(h * (h + 1))
  have hp : 0 < h := by linarith only [hh]
  have hS : 0 < S := by unfold S; positivity
  have hsq : S ^ 2 = h * (h + 1) := sq_sqrt (by positivity)
  have h₂ : (√2) ^ 2 = 2 := sq_sqrt (by norm_num)
  have hb : √2 < 3 / 2 := by
    by_contra! h
    linarith only [h₂, pow_le_pow_left₀ (by norm_num) h 2]
  have hlo : h + (√2 - 1) ≤ S := by
    by_contra! hc
    have hs := pow_lt_pow_left₀ hc hS.le (by decide : (2 : ℕ) ≠ 0)
    linarith only [hs, hsq, h₂, mul_nonneg (sub_nonneg.mpr hh) (sub_nonneg.mpr hb.le)]
  have hhi : S < h + 1 / 2 := by
    by_contra! hc
    have hs := pow_le_pow_left₀ (by positivity) hc 2
    linarith only [hs, hsq]
  have hn : |R * V - S| < √2 - 1 := by
    rw [show R * V - S = (R - S / V) * V by rw [sub_mul, div_mul_cancel₀ _ hv.ne'],
      abs_mul, abs_of_pos hv]
    exact (lt_div_iff₀ hv).mp hr
  rw [abs_lt] at hn
  exact ⟨by linarith only [hn.1, hlo], by linarith only [hn.2, hhi, hb]⟩

/-- The two positive cross products are h and h+1 in one order. -/
theorem errors_opposite {R a z r q h : ℝ}
    (ha : 0 < a) (hz : 0 < z) (hr : 0 < r) (hq : 0 < q) (hh : 0 < h)
    (hprod : a * r * (z * q) = h * (h + 1)) (hdet : (a * q - r * z) ^ 2 = 1)
    (hlo : h < R * (z * q)) (hhi : R * (z * q) < h + 1) :
    (a - R * z) * (r - R * q) < 0 := by
  have hsum : a * q + r * z = 2 * h + 1 := by
    have hp : 0 < a * q + r * z + (2 * h + 1) := by positivity
    apply mul_right_cancel₀ hp.ne'
    linarith only [hprod, hdet]
  apply lt_of_mul_lt_mul_right _ (mul_pos hz hq).le
  rw [zero_mul, show (a - R * z) * (r - R * q) * (z * q) =
      (a * q - R * (z * q)) * (r * z - R * (z * q)) by ring]
  rcases sq_eq_one_iff.mp hdet with hs | hs
  · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
  · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)

end Brocard.Draft.Middle
