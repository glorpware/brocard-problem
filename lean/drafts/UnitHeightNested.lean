import Mathlib

/-!
Claim A4.80. For nested assignments with agreement product C = U V
every primitive unit representative of height H ≥ 2 has H ≥ C + U + V.

Uncompiled draft. This is the integer estimate in the orientation U > V
after solving for the two coefficients, with f positive. When U = V = 1
the odd coordinates give the bound separately.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

private theorem not_both_even {u v : ℤ} (hc : IsCoprime u v)
    (hu : 2 ∣ u) (hv : 2 ∣ v) : False := by
  have h := Int.isUnit_iff.mp (hc.isUnit_of_dvd' hu hv)
  omega

private theorem not_unit_pair {U V : ℤ} (hV : 0 < V) (hg : V < U) (h₂ : U ≤ V + 2)
    (hc : IsCoprime (U ^ 2 - V) (V ^ 2 + U)) : False := by
  rcases (show U = V + 1 ∨ U = V + 2 by omega) with rfl | rfl
  · rw [show (V + 1) ^ 2 - V = V ^ 2 + (V + 1) by ring] at hc
    have h := Int.isUnit_iff.mp (hc.isUnit_of_dvd (dvd_refl _))
    rcases h with h | h <;> nlinarith only [h, hV, sq_nonneg V]
  · obtain ⟨k, hk⟩ := Int.two_dvd_mul_add_one V
    apply not_both_even hc
    · refine ⟨k + V + 2, ?_⟩
      nlinarith only [hk]
    · refine ⟨k + 1, ?_⟩
      nlinarith only [hk]

private theorem nested_large {U V f H : ℤ} (hV : 0 < V) (hg : V < U)
    (hf : 0 < f) (ht : f * (U * V + 1) * U ≤ (V + 1) * H)
    (hor : 2 ≤ f ∨ V + 3 ≤ U) : U * V + U + V ≤ H := by
  have hU : 0 < U := by omega
  have hc : 0 < U * V + 1 := by positivity
  apply le_of_mul_le_mul_left _ (show 0 < V + 1 by omega)
  apply le_trans _ ht
  rcases hor with hf' | hg'
  · have h₁ : U * V + U + V ≤ 2 * (U * V + 1) := by
      nlinarith only [mul_nonneg (show 0 ≤ U - 1 by omega) (show 0 ≤ V - 1 by omega)]
    calc
      _ ≤ U * (2 * (U * V + 1)) :=
        mul_le_mul (by omega) h₁ (by positivity) hU.le
      _ ≤ _ := by nlinarith only [mul_le_mul_of_nonneg_right hf' (mul_pos hc hU).le]
  · have h₁ : 0 ≤ U * (U - V - 2) - V - 1 := by
      nlinarith only [hg', mul_nonneg hU.le (show 0 ≤ U - V - 3 by omega)]
    nlinarith only [mul_nonneg hV.le h₁,
      mul_le_mul_of_nonneg_right (show 1 ≤ f by omega) (mul_pos hc hU).le]

theorem nested_height {U V e f H : ℤ} (hV : 0 < V) (hg : V < U)
    (hc : IsCoprime U V) (he : e ≠ 0) (hf : 0 < f)
    (huv : IsCoprime (f * U ^ 2 - e * V) (e * V ^ 2 + f * U))
    (hu : f * U ^ 2 - e * V ≤ H) (hv : e * V ^ 2 + f * U ≤ H) :
    U * V + U + V ≤ H := by
  have hU : 0 < U := by omega
  have ht : f * (U * V + 1) * U ≤ (V + 1) * H := by
    nlinarith only [mul_le_mul_of_nonneg_right hu hV.le, hv]
  by_cases h : 2 ≤ f ∨ V + 3 ≤ U
  · exact nested_large hV hg hf ht h
  have h₁ : f = 1 := by omega
  subst f
  simp only [one_mul] at hu hv huv
  by_cases hn : e < 0
  · nlinarith only [hu, mul_nonneg hU.le (show 0 ≤ U - V - 1 by omega),
      mul_nonneg hV.le (show 0 ≤ -e - 1 by omega)]
  by_cases h₂ : e = 1
  · subst e
    simp only [one_mul] at huv
    exact (not_unit_pair hV hg (by omega) huv).elim
  have he' : 2 ≤ e := by omega
  by_cases h₃ : U < 2 * V
  · nlinarith only [hv, mul_nonneg hV.le (show 0 ≤ 2 * V - U - 1 by omega),
      mul_le_mul_of_nonneg_right he' (sq_nonneg V)]
  have hsmall : V = 1 ∨ U = 4 ∧ V = 2 := by omega
  rcases hsmall with rfl | ⟨rfl, rfl⟩
  · by_contra! hlt
    rcases (show U = 2 ∨ U = 3 by omega) with rfl | rfl
    · have he₂ : e = 2 := by norm_num at hu hv hlt; omega
      subst e
      exact not_both_even huv (by norm_num) (by norm_num)
    · have he₃ : e = 3 := by norm_num at hu hv hlt; omega
      subst e
      exact not_both_even huv (by norm_num) (by norm_num)
  · exact (not_both_even hc (by norm_num) (by norm_num)).elim

end Brocard.Draft.UnitHeight.Pair
