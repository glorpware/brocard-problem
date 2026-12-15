import drafts.UnitHeightOpposite

/-!
Claim A4.55. For opposite assignments at N ≥ H⁴, put R = N/H⁴.
The two scaled products R e K² and R f L² are strictly smaller than
min(v,u−1) and min(u,v−1) respectively.

Uncompiled draft. All inequalities are cleared of denominators.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Positive

variable {T : Target} (P : Positive T)

/-- With either sign, absorb the signed term in the second factor. -/
theorem sharp_bound (ha : 0 ≤ T.v ^ 2 * P.e + T.u * P.K) :
    T.N * (P.K ^ 2 * P.e) < T.v * |T.u| ^ 4 := by
  have hp : 0 < T.v * P.b - T.u := by rw [← P.hres]; exact mul_pos P.ha P.e_pos
  have hb : P.K * (T.v * P.b - T.u) ≤ T.v * |T.u| ^ 2 := by
    rw [sq_abs]
    nlinarith only [ha, congrArg (fun x => T.v * x) P.quotient_eq]
  calc
    _ = P.K * P.b * (P.K * (T.v * P.b - T.u)) := by
      linear_combination P.K ^ 2 * P.residue_eq
    _ < |T.u| ^ 2 * (P.K * (T.v * P.b - T.u)) :=
      mul_lt_mul_of_pos_right P.small (mul_pos P.hK hp)
    _ ≤ |T.u| ^ 2 * (T.v * |T.u| ^ 2) := mul_le_mul_of_nonneg_left hb (sq_nonneg _)
    _ = _ := by ring

/-- Clear R from the two bounds. The second uses the extra unit of slack. -/
theorem slack_of_sharp (hs : T.N * (P.K ^ 2 * P.e) < T.v * |T.u| ^ 4) :
    T.N * (P.K ^ 2 * P.e) < T.v * T.H ^ 4 ∧
    T.N * (P.K ^ 2 * P.e) < (|T.u| - 1) * T.H ^ 4 := by
  have hv := hs.trans_le (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ T.hu.le T.huH 4) T.hv.le)
  refine ⟨hv, ?_⟩
  have hU : 2 ≤ |T.u| := by
    have hu := T.hu
    by_contra! h
    have he : |T.u| = 1 := by omega
    have hg : 1 ≤ P.K ^ 2 * (T.v * P.e) := by
      have := mul_pos (pow_pos P.hK 2) (mul_pos T.hv P.e_pos)
      omega
    have := P.term_bound
    rw [he, one_pow] at this
    omega
  by_cases h : |T.u| = T.H
  · have hlt : T.v ≤ |T.u| - 1 := by have := T.hne; have := T.hvH; omega
    exact hv.trans_le (mul_le_mul_of_nonneg_right hlt (by positivity))
  have h₁ : |T.u| + 1 ≤ T.H := by have := T.huH; omega
  have h₂ : |T.u| ^ 3 ≤ (|T.u| - 1) * T.H ^ 2 := by
    calc
      _ ≤ (|T.u| - 1) * (|T.u| + 1) ^ 2 := by nlinarith only [hU, sq_nonneg (|T.u| - 2)]
      _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) h₁ 2)
        (by linarith)
  calc
    _ < T.v * |T.u| ^ 4 := hs
    _ ≤ T.H * (T.H * ((|T.u| - 1) * T.H ^ 2)) := by
      rw [show |T.u| ^ 4 = |T.u| * |T.u| ^ 3 by ring]
      exact mul_le_mul T.hvH (mul_le_mul T.huH h₂ (by positivity) (T.hu.le.trans T.huH))
        (by positivity) (T.hu.le.trans T.huH)
    _ = _ := by ring

theorem opposite_bounds (Q : Positive T.dual) (hu : 0 < T.u) :
    T.N * (P.K ^ 2 * P.e) < T.v * T.H ^ 4 ∧
    T.N * (P.K ^ 2 * P.e) < (T.u - 1) * T.H ^ 4 ∧
    T.N * (Q.K ^ 2 * Q.e) < T.u * T.H ^ 4 ∧
    T.N * (Q.K ^ 2 * Q.e) < (T.v - 1) * T.H ^ 4 := by
  have hp := P.sharp_bound (add_nonneg (mul_nonneg (sq_nonneg _) P.e_pos.le)
    (mul_nonneg hu.le P.hK.le))
  have hb := P.slack_of_sharp hp
  rw [abs_of_pos hu] at hp hb
  have hH := T.hv.trans_le T.hvH
  have h₁ : T.H ^ 3 < T.u ^ 4 := by
    apply lt_of_mul_lt_mul_left _ hH.le
    calc
      _ = T.H ^ 4 := by ring
      _ ≤ T.N := T.hN
      _ ≤ T.N * (P.K ^ 2 * P.e) :=
        le_mul_of_one_le_right T.pos.le (by have := mul_pos (pow_pos P.hK 2) P.e_pos; omega)
      _ < _ := hp
      _ ≤ _ := mul_le_mul_of_nonneg_right T.hvH (by positivity)
  have h₂ : Q.K ^ 2 < T.H := by
    have hq := Q.square_bound
    simp only [Target.dual, if_pos hu.le, abs_neg, abs_of_pos T.hv] at hq
    apply lt_of_mul_lt_mul_left _ (sq_nonneg T.H)
    calc
      _ ≤ T.H ^ 2 * (Q.K ^ 2 * Q.e) := mul_le_mul_of_nonneg_left
        (le_mul_of_one_le_right (sq_nonneg _) (by have := Q.e_pos; omega)) (sq_nonneg _)
      _ < T.v ^ 3 := hq
      _ ≤ T.H ^ 3 := pow_le_pow_left₀ T.hv.le T.hvH 3
      _ = _ := by ring
  have h₃ : T.v * Q.K < T.u ^ 2 := by
    have hl : (T.v * Q.K) ^ 2 < (T.u ^ 2) ^ 2 := by
      rw [mul_pow]
      calc
        _ ≤ T.H ^ 2 * T.H :=
          mul_le_mul (pow_le_pow_left₀ T.hv.le T.hvH 2) h₂.le (sq_nonneg _) (sq_nonneg _)
        _ = T.H ^ 3 := by ring
        _ < _ := h₁
        _ = _ := by ring
    nlinarith only [hl, sq_nonneg T.u]
  have hq := Q.slack_of_sharp (Q.sharp_bound (by
    simp only [Target.dual, if_pos hu.le, abs_of_pos hu]
    nlinarith only [h₃, le_mul_of_one_le_right (sq_nonneg T.u)
      (show 1 ≤ Q.e by have := Q.e_pos; omega)]))
  simp only [Target.dual, if_pos hu.le, abs_of_pos hu, abs_neg, abs_of_pos T.hv] at hq
  exact ⟨hb.1, hb.2, hq⟩

end Brocard.Draft.UnitHeight.Positive
