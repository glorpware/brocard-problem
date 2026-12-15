import Mathlib

/-!
Claim A4.85. For a pair with G = B² C + 1 and B = C + 1 the
normalized height is at least B C + B U + V when U > V. A third
assignment violates the extreme-pair inequalities.

Uncompiled draft. We use f > 0 and the coefficient congruence from
A4.84. The case U = V = 1 is dealt with in the complementary case.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

/-- An extreme pair cannot satisfy both strict inequalities and have
ratio at least G / B on the same modulus. -/
theorem quotient_one_isolated {G B C X Y Z : ℤ} (hC : 0 < C) (hB : B = C + 1)
    (hG : G = B ^ 2 * C + 1) (hy : 0 < Y) (hz : Y < Z) (hx : X < Y ^ 3)
    (hN : X * Y * Z = G * B * C) (hr : G * Y ≤ X * B) : False := by
  have hb : 0 < B := by omega
  have hg : 0 < G := by rw [hG]; positivity
  have h₁ : Y ^ 2 * Z ≤ B ^ 2 * C := by
    apply le_of_mul_le_mul_left _ hg
    nlinarith only [mul_le_mul_of_nonneg_right hr (mul_pos hy (hy.trans hz)).le,
      congrArg (fun a : ℤ => a * B) hN]
  have h₂ : Y ≤ C := by
    by_contra! h
    have hyb : B ≤ Y := by omega
    have h' := mul_lt_mul_of_pos_left (h.trans hz) (pow_pos hb 2)
    have h'' := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hb.le hyb 2) (hy.trans hz).le
    exact (h'.trans_le (h''.trans h₁)).false
  have h₃ : Y ^ 2 * B < G := by
    have h' : Y ≤ B := by omega
    have h'' := mul_le_mul h₂ h' hy.le hC.le
    nlinarith only [hG, mul_le_mul_of_nonneg_right h'' hb.le]
  nlinarith only [hr, mul_lt_mul_of_pos_right h₃ hy, mul_lt_mul_of_pos_right hx hb]

private theorem consecutive_coefficient {V B e H : ℤ} (hV : 0 < V)
    (hb : B = (V + 1) * V + 1) (hd : B ∣ (V + 1) ^ 3 - e)
    (hc : IsCoprime (B * (V + 1) ^ 2 - e * V) (e * B * V ^ 2 + (V + 1)))
    (hu : B * (V + 1) ^ 2 - e * V ≤ H) (hv : e * B * V ^ 2 + (V + 1) ≤ H) :
    B * (V + 1) ^ 2 + V ≤ H := by
  have hB : 3 ≤ B := by nlinarith
  have hdiv : B ∣ e + 1 := by
    have ht : B ∣ (V + 1) ^ 3 + 1 := ⟨V + 2, by rw [hb]; ring⟩
    convert dvd_sub ht hd using 1
    ring
  by_cases hn : e ≤ -1
  · nlinarith only [hu, mul_nonneg (show 0 ≤ -1 - e by omega) hV.le]
  have he : (V + 1) * V ≤ e := by
    have h' := Int.le_of_dvd (show 0 < e + 1 by omega) hdiv
    omega
  by_cases h : V = 1
  · subst V
    norm_num at hb
    subst B
    norm_num at hu hv he hdiv ⊢
    by_cases h' : e = 2
    · subst e
      have h'' := Int.isUnit_iff.mp
        (hc.isUnit_of_dvd' (x := 2) (by norm_num) (by norm_num))
      omega
    omega
  have h₁ : V + 1 ≤ V ^ 3 := by
    have h₂ : V + 1 ≤ V ^ 2 := by
      nlinarith only [show 2 ≤ V by omega,
        mul_nonneg (show 0 ≤ V - 2 by omega) hV.le]
    nlinarith only [h₂, mul_nonneg (sq_nonneg V) (show 0 ≤ V - 1 by omega)]
  have h₂ : (V + 1) ^ 2 ≤ e * V ^ 2 := by
    nlinarith only [mul_le_mul_of_nonneg_right he (sq_nonneg V),
      mul_le_mul_of_nonneg_left h₁ (show 0 ≤ V + 1 by omega)]
  nlinarith only [hv, mul_le_mul_of_nonneg_left h₂ (show 0 ≤ B by omega)]

theorem quotient_one_height {U V B C e f H : ℤ} (hV : 0 < V) (hUV : V < U)
    (hC : C = U * V) (hB : B = C + 1) (hf : 0 < f) (hd : B ∣ f * U ^ 3 - e)
    (hc : IsCoprime (f * B * U ^ 2 - e * V) (e * B * V ^ 2 + f * U))
    (hu : f * B * U ^ 2 - e * V ≤ H) (hv : e * B * V ^ 2 + f * U ≤ H) :
    B * C + B * U + V ≤ H := by
  have hU : 2 ≤ U := by omega
  have h₁ : U ≤ C := by
    rw [hC]
    exact le_mul_of_one_le_right (by omega) (by omega)
  have h₂ : V ^ 2 ≤ C := by rw [hC, pow_two]; exact mul_le_mul_of_nonneg_right hUV.le hV.le
  have hb : 3 ≤ B := by omega
  have hbp : 0 < B := by omega
  have hcp : 0 < C := by omega
  by_cases hs : f = 1 ∧ U = V + 1
  · obtain ⟨rfl, rfl⟩ := hs
    simp only [one_mul] at hc hu hv hd
    rw [show B * C + B * (V + 1) + V = B * (V + 1) ^ 2 + V by rw [hC]; ring]
    exact consecutive_coefficient hV (by omega) hd hc hu hv
  have h₃ : V + 2 ≤ f * U := by
    rcases (show V + 2 ≤ U ∨ 2 ≤ f by omega) with h | h
    · nlinarith only [h, mul_nonneg (show 0 ≤ f - 1 by omega) (show 0 ≤ U by omega)]
    · nlinarith only [hUV, hV, mul_le_mul_of_nonneg_right h (show 0 ≤ U by omega)]
  have h₄ : B * (V ^ 2 + C + U) ≤ B ^ 2 * C := by
    have ht : V ^ 2 + C + U ≤ B * C := by
      nlinarith only [h₁, h₂, mul_le_mul_of_nonneg_right hb hcp.le]
    nlinarith only [mul_le_mul_of_nonneg_left ht hbp.le]
  have ht : f * (B ^ 2 * C + 1) * U ≤ (B * V + 1) * H := by
    rw [hC]
    nlinarith only [hv, mul_le_mul_of_nonneg_right hu (mul_pos hbp hV).le]
  apply le_of_mul_le_mul_left _ (show 0 < B * V + 1 by positivity)
  have h₅ := mul_le_mul_of_nonneg_left h₃ (show 0 ≤ B ^ 2 * C + 1 by positivity)
  have hi : (B * V + 1) * (B * C + B * U + V) =
      B ^ 2 * C * (V + 1) + B * (V ^ 2 + C + U) + V := by rw [hC]; ring
  nlinarith only [ht, hi, h₄, h₅]

end Brocard.Draft.UnitHeight.Pair
