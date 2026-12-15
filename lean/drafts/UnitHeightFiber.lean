import drafts.UnitHeightCollision

/-!
Claim A4.53, nontrivial targets. For primitive unit coordinates with
v > 0 and |u| ≠ v, three different accepted coprime factorizations
are impossible if the modulus reaches the fourth power of the height.

Uncompiled draft. The height-one targets 1 and −1 are handled separately
in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

/-- An accepted factorization for the full unit target u/v. -/
structure Assignment (T : Target) where
  a : ℤ
  b : ℤ
  ha : 0 < a
  hb : 0 < b
  hab : a * b = T.N
  hcop : IsCoprime a b
  hleft : a ∣ T.v * b - T.u
  hright : b ∣ T.u * a + T.v

namespace Target

/-- Complement the target and keep the denominator positive. -/
def dual (T : Target) : Target where
  N := T.N
  u := if 0 ≤ T.u then -T.v else T.v
  v := |T.u|
  H := T.H
  hu := by split <;> simpa [abs_of_pos T.hv] using T.hv
  hv := T.hu
  hH := T.hH
  huH := by split <;> simpa [abs_of_pos T.hv] using T.hvH
  hvH := T.huH
  hne := by split <;> simpa [abs_of_pos T.hv] using T.hne.symm
  hN := T.hN
  huv := by
    split
    · exact T.huv.symm.neg_left.abs_right
    · exact T.huv.symm.abs_right
  huN := by split <;> first | exact T.hvN.neg_left | exact T.hvN
  hvN := T.huN.abs_left

end Target

namespace Assignment

variable {T : Target} (P Q R : Assignment T)

def dual : Assignment T.dual where
  a := P.b
  b := P.a
  ha := P.hb
  hb := P.ha
  hab := (mul_comm _ _).trans P.hab
  hcop := P.hcop.symm
  hleft := by
    change P.b ∣ |T.u| * P.a - (if 0 ≤ T.u then -T.v else T.v)
    by_cases h : 0 ≤ T.u
    · simpa [h, abs_of_nonneg h] using P.hright
    · rw [if_neg h, abs_of_neg (not_le.mp h), neg_mul,
        show -(T.u * P.a) - T.v = -(T.u * P.a + T.v) by ring]
      exact dvd_neg.mpr P.hright
  hright := by
    change P.a ∣ (if 0 ≤ T.u then -T.v else T.v) * P.b + |T.u|
    by_cases h : 0 ≤ T.u
    · rw [if_pos h, abs_of_nonneg h, neg_mul,
        show -(T.v * P.b) + T.u = -(T.v * P.b - T.u) by ring]
      exact dvd_neg.mpr P.hleft
    · rw [if_neg h, abs_of_neg (not_le.mp h), ← sub_eq_add_neg]
      exact P.hleft

def numerator : ℤ := T.u ^ 2 * P.a - T.v ^ 2 * P.b + T.u * T.v

theorem dual_numerator : P.dual.numerator = -P.numerator := by
  by_cases h : 0 ≤ T.u
  · simp only [numerator, dual, Target.dual, if_pos h, abs_of_nonneg h]
    ring
  · simp only [numerator, dual, Target.dual, if_neg h, abs_of_neg (not_le.mp h)]
    ring

theorem divisible : T.N ∣ P.numerator := by
  rw [← P.hab]
  apply P.hcop.mul_dvd
  · rw [show P.numerator = T.u ^ 2 * P.a - T.v * (T.v * P.b - T.u) by
        unfold numerator
        ring]
    exact dvd_sub (dvd_mul_left _ _) (dvd_mul_of_dvd_right P.hleft _)
  · rw [show P.numerator = T.u * (T.u * P.a + T.v) - T.v ^ 2 * P.b by
        unfold numerator
        ring]
    exact dvd_sub (dvd_mul_of_dvd_right P.hright _) (dvd_mul_left _ _)

theorem nonzero : P.numerator ≠ 0 := by
  intro h
  unfold numerator at h
  have hb : IsCoprime T.u P.b :=
    T.huN.of_isCoprime_of_dvd_right ⟨P.a, P.hab.symm.trans (mul_comm _ _)⟩
  have ha : IsCoprime T.v P.a :=
    T.hvN.of_isCoprime_of_dvd_right ⟨P.b, P.hab.symm⟩
  have hu : T.u ∣ T.v ^ 2 * P.b := ⟨T.u * P.a + T.v, by linear_combination -h⟩
  have hv : T.v ∣ T.u ^ 2 * P.a := ⟨T.v * P.b - T.u, by linear_combination h⟩
  have hu' := Int.isUnit_iff.mp ((T.huv.pow_right.mul_right hb).isUnit_of_dvd hu)
  have hv' := Int.isUnit_iff.mp ((T.huv.symm.pow_right.mul_right ha).isUnit_of_dvd hv)
  have hp := T.hv
  apply T.hne
  have hv1 : T.v = 1 := by omega
  rcases hu' with h₁ | h₁ <;> norm_num [h₁, hv1]

private theorem positive_witness (h : 0 < P.numerator) :
    ∃ S : Positive T, S.a = P.a ∧ S.b = P.b := by
  obtain ⟨K, hK⟩ := P.divisible
  obtain ⟨e, he⟩ := P.hleft
  have hk : 0 < K := by
    by_contra! hsmall
    exact h.not_ge (hK.trans_le (mul_nonpos_of_nonneg_of_nonpos T.pos.le hsmall))
  exact ⟨⟨P.a, P.b, K, e, P.ha, P.hb, hk, P.hab, he.symm,
    (mul_comm _ _).trans hK.symm⟩, rfl, rfl⟩

private theorem eq_of_pos (hp : 0 < P.numerator) (hq : 0 < Q.numerator) :
    P.a = Q.a ∧ P.b = Q.b := by
  obtain ⟨S, hsa, hsb⟩ := P.positive_witness hp
  obtain ⟨U, hua, hub⟩ := Q.positive_witness hq
  rw [← hsa, ← hsb, ← hua, ← hub]
  exact S.factors_unique U

theorem eq_of_neg (hp : P.numerator < 0) (hq : Q.numerator < 0) :
    P.b = Q.b := by
  have h₁ : 0 < P.dual.numerator := by rw [dual_numerator]; exact neg_pos.mpr hp
  have h₂ : 0 < Q.dual.numerator := by rw [dual_numerator]; exact neg_pos.mpr hq
  exact (P.dual.eq_of_pos Q.dual h₁ h₂).1

/-- Among any three accepted factorizations, two coincide on the second factor. -/
theorem at_most_two : P.b = Q.b ∨ P.b = R.b ∨ Q.b = R.b := by
  rcases lt_or_gt_of_ne P.nonzero with hp | hp <;>
    rcases lt_or_gt_of_ne Q.nonzero with hq | hq <;>
    rcases lt_or_gt_of_ne R.nonzero with hr | hr
  · exact Or.inl (P.eq_of_neg Q hp hq)
  · exact Or.inl (P.eq_of_neg Q hp hq)
  · exact Or.inr (Or.inl (P.eq_of_neg R hp hr))
  · exact Or.inr (Or.inr (Q.eq_of_pos R hq hr).2)
  · exact Or.inr (Or.inr (Q.eq_of_neg R hq hr))
  · exact Or.inr (Or.inl (P.eq_of_pos R hp hr).2)
  · exact Or.inl (P.eq_of_pos Q hp hq).2
  · exact Or.inl (P.eq_of_pos Q hp hq).2

end Assignment

end Brocard.Draft.UnitHeight
