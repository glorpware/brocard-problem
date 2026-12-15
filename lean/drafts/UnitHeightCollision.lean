import drafts.UnitHeightProducts

/-!
Claim A4.53, collision step. At the fourth-power threshold there are
no two positive assignments with different quotients for the same target.

Uncompiled draft. All size comparisons below take place in the integers.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Positive

variable {T : Target} (P Q : Positive T)

theorem K_le : P.K ≤ T.H := calc
  _ ≤ P.K * P.e := le_mul_of_one_le_right P.hK.le (by linarith [P.e_pos])
  _ ≤ _ := P.product_le.trans T.hvH

/-- Cancel H² from the larger-scale estimate in A4.52. -/
theorem square_bound : T.H ^ 2 * (P.K ^ 2 * P.e) < |T.u| ^ 3 := by
  have he : |T.u| * T.v + P.K ≤ T.H ^ 2 := by linarith [T.slack, P.K_le]
  apply lt_of_mul_lt_mul_left _ (sq_nonneg T.H)
  calc
    _ = T.H ^ 4 * (P.K * (P.K * P.e)) := by ring
    _ ≤ T.N * (P.K * (P.K * P.e)) :=
      mul_le_mul_of_nonneg_right T.hN (mul_nonneg P.hK.le (mul_nonneg P.hK.le P.e_pos.le))
    _ < _ := P.scale_bound P.hK le_rfl
    _ ≤ T.H ^ 2 * |T.u| ^ 3 := by
      rw [mul_comm (T.H ^ 2)]
      exact mul_le_mul_of_nonneg_left he (pow_nonneg T.hu.le _)

theorem term_bound : P.K ^ 2 * (T.v * P.e) < |T.u| ^ 2 := by
  apply lt_of_mul_lt_mul_left _ (sq_nonneg T.H)
  have he : |T.u| * T.v ≤ T.H ^ 2 := by linarith [T.slack, T.hH]
  nlinarith only [mul_lt_mul_of_pos_right P.square_bound T.hv,
    mul_le_mul_of_nonneg_left he (sq_nonneg |T.u|)]

theorem error_bound : T.H ^ 2 * (P.K * P.e) < |T.u| ^ 3 := by
  have h : P.K * P.e ≤ P.K ^ 2 * P.e := by
    apply mul_le_mul_of_nonneg_right _ P.e_pos.le
    rw [pow_two]
    exact le_mul_of_one_le_right P.hK.le (by have := P.hK; omega)
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left h (sq_nonneg _)) P.square_bound

private theorem cubic : T.N * (P.K * P.e) ^ 2 =
    T.v * P.e * (T.u ^ 2 - T.v * P.e) ^ 2 -
      T.u * (P.K * P.e) * (T.u ^ 2 - T.v * P.e) := by
  rw [← P.quotient_eq]
  linear_combination P.K ^ 2 * P.e * P.residue_eq

/-- The factor left after subtracting the cubics and cancelling v(e − f). -/
theorem eliminant (hK : Q.K < P.K) :
    (T.u ^ 2) ^ 2 - 2 * T.u ^ 2 * (T.v * P.e + T.v * Q.e) +
      ((T.v * P.e) ^ 2 + T.v * P.e * (T.v * Q.e) + (T.v * Q.e) ^ 2) +
      T.u * (P.K * P.e) = 0 := by
  have ht := P.common_product Q
  have hne : P.e ≠ Q.e := by
    intro he
    rw [← he] at ht
    exact hK.ne (mul_right_cancel₀ P.e_pos.ne' ht).symm
  have hq := Q.cubic
  rw [← ht] at hq
  apply mul_left_cancel₀ (mul_ne_zero T.hv.ne' (sub_ne_zero.mpr hne))
  linear_combination hq - P.cubic

private theorem no_large_K (hK : Q.K < P.K) (hk : 3 ≤ P.K) : False := by
  have ha := mul_pos T.hv P.e_pos
  have hb := mul_pos T.hv Q.e_pos
  have ht := mul_pos P.hK P.e_pos
  have hf : T.v * Q.e ≤ P.K * (T.v * P.e) := by
    have h : Q.e ≤ Q.K * Q.e :=
      le_mul_of_one_le_left Q.e_pos.le (by have := Q.hK; omega)
    rw [← P.common_product Q] at h
    nlinarith only [mul_le_mul_of_nonneg_left h T.hv.le]
  have hcoeff : 9 * (P.K + 1) ≤ 4 * P.K ^ 2 := by
    nlinarith only [hk, sq_nonneg (P.K - 3)]
  have hs : 9 * (T.v * P.e + T.v * Q.e) < 4 * |T.u| ^ 2 := by
    nlinarith only [hf, P.term_bound, mul_le_mul_of_nonneg_right hcoeff ha.le]
  have hh : 9 ≤ T.H ^ 2 := by nlinarith [show 3 ≤ T.H from hk.trans P.K_le]
  have he : 9 * (P.K * P.e) < |T.u| ^ 3 :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_right hh ht.le) P.error_bound
  have hc := P.eliminant Q hK
  rw [← sq_abs T.u] at hc
  nlinarith only [hc, mul_lt_mul_of_pos_left hs (pow_pos T.hu 2),
    mul_lt_mul_of_pos_left he T.hu, mul_le_mul_of_nonneg_right (neg_le_abs T.u) ht.le,
    sq_nonneg (T.v * P.e), sq_nonneg (T.v * Q.e), mul_pos ha hb]

private theorem no_two (hK : Q.K < P.K) (hk : P.K = 2) : False := by
  have hl : Q.K = 1 := by have := Q.hK; omega
  have hf : Q.e = 2 * P.e := by
    have h := P.common_product Q
    rw [hl, hk, one_mul] at h
    exact h.symm
  have hc := P.eliminant Q hK
  rw [hf] at hc
  have hd : T.u ∣ 7 * (T.v * P.e) ^ 2 := by
    refine ⟨-(T.u ^ 3 - 6 * T.u * (T.v * P.e) + P.K * P.e), ?_⟩
    linear_combination hc
  have hb : IsCoprime T.u P.b :=
    T.huN.of_isCoprime_of_dvd_right ⟨P.a, P.hab.symm.trans (mul_comm _ _)⟩
  have hae : IsCoprime T.u (P.a * P.e) := by
    rw [P.hres]
    simpa [sub_eq_add_neg] using (T.huv.mul_right hb).add_mul_left_right (-1)
  have he : IsCoprime T.u ((T.v * P.e) ^ 2) :=
    (T.huv.mul_right hae.of_mul_right_right).pow_right
  have hd7 : |T.u| ∣ 7 := (abs_dvd _ _).mpr (he.dvd_of_dvd_mul_right hd)
  have hu : |T.u| = 7 := by
    have h₁ : 1 < |T.u| := by
      by_contra! h
      have hh := pow_le_pow_left₀ T.hu.le h 2
      have hb₁ : 1 ≤ P.K * P.b := by linarith [mul_pos P.hK P.hb]
      nlinarith only [P.small, hh, hb₁]
    have h₂ : |T.u| ≤ 7 := Int.le_of_dvd (by decide) hd7
    generalize |T.u| = m at h₁ h₂ hd7 ⊢
    interval_cases m <;> norm_num at hd7 ⊢
  have hH : 7 ≤ T.H := by linarith [T.huH]
  have hv : 8 * T.v ≤ T.H ^ 2 := by
    rcases eq_or_lt_of_le hH with h | h
    · have h₁ : T.v ≤ 6 := by
        have := T.hne
        have hvH := T.hvH
        omega
      rw [← h]
      linarith
    · have h₁ : 8 ≤ T.H := by omega
      nlinarith [T.hvH]
  have hbound := P.square_bound
  rw [hk, hu] at hbound
  have ha : T.v * P.e ≤ 10 := by
    have hh := mul_le_mul_of_nonneg_right hv P.e_pos.le
    have hlt : 32 * (T.v * P.e) < 343 := by nlinarith only [hh, hbound]
    omega
  have ht := P.error_bound
  rw [hu] at ht
  have ht' : P.K * P.e < 7 := by
    have hh : 49 ≤ T.H ^ 2 := by nlinarith [hH]
    nlinarith only [ht, mul_le_mul_of_nonneg_right hh (mul_pos P.hK P.e_pos).le]
  have hu' : -7 ≤ T.u := by linarith [neg_le_abs T.u]
  have he' : -49 < T.u * (P.K * P.e) := by
    linarith [mul_le_mul_of_nonneg_right hu' (mul_pos P.hK P.e_pos).le]
  rw [← sq_abs T.u, hu] at hc
  nlinarith only [hc, he', ha, sq_nonneg (T.v * P.e - 10)]

/-- Ordered positive quotients cannot collide. -/
theorem no_ordered_pair (hK : Q.K < P.K) : False := by
  by_cases hk : 3 ≤ P.K
  · exact P.no_large_K Q hK hk
  · exact P.no_two Q hK (by have := Q.hK; omega)

/-- In particular, two positive assignments have the very same factors. -/
theorem factors_unique : P.a = Q.a ∧ P.b = Q.b := by
  have hk : P.K = Q.K := by
    rcases lt_trichotomy P.K Q.K with h | h | h
    · exact (Q.no_ordered_pair P h).elim
    · exact h
    · exact (P.no_ordered_pair Q h).elim
  have he : P.e = Q.e := by
    have h := P.common_product Q
    rw [hk] at h
    exact mul_left_cancel₀ Q.hK.ne' h
  have hb : P.b = Q.b := by
    apply mul_left_cancel₀ Q.hK.ne'
    rw [Q.quotient_eq, ← hk, P.quotient_eq, he]
  refine ⟨?_, hb⟩
  apply mul_right_cancel₀ P.hb.ne'
  rw [P.hab, hb, Q.hab]

end Brocard.Draft.UnitHeight.Positive
