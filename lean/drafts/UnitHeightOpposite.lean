import drafts.UnitHeightFiber

/-!
Claim A4.54. For opposite quotient signs there are two successive pairs
of congruences, first modulo the target coordinates and then modulo the
assignment parameters. They do not require the parameters to be coprime.

Uncompiled draft. Take the positive assignment on T and complement the
negative assignment, giving a positive one on T.dual. Write K,e and L,f
for their respective quotients and parameters.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

namespace Positive

variable {T : Target} (P : Positive T)

theorem coprime_b : IsCoprime T.u P.b :=
  T.huN.of_isCoprime_of_dvd_right ⟨P.a, P.hab.symm.trans (mul_comm _ _)⟩

theorem e_coprime_u : IsCoprime T.u P.e := by
  have h : IsCoprime T.u (P.a * P.e + T.u * 1) := by
    rw [P.hres, mul_one, sub_add_cancel]
    exact T.huv.mul_right P.coprime_b
  exact h.of_add_mul_left_right.of_isCoprime_of_dvd_right ⟨P.a, mul_comm _ _⟩

theorem e_coprime_v : IsCoprime T.v P.e := by
  have h : IsCoprime T.v (P.a * P.e + T.v * (-P.b)) := by
    rw [P.hres, mul_neg, show T.v * P.b - T.u + -(T.v * P.b) = -T.u by ring]
    exact T.huv.symm.neg_right
  exact h.of_add_mul_left_right.of_isCoprime_of_dvd_right ⟨P.a, mul_comm _ _⟩

theorem e_coprime_b : IsCoprime P.e P.b := by
  have h : IsCoprime (P.a * P.e + (-T.v) * P.b) P.b := by
    rw [P.hres, neg_mul, show T.v * P.b - T.u + -(T.v * P.b) = -T.u by ring]
    exact P.coprime_b.neg_left
  exact h.of_add_mul_right_left.of_isCoprime_of_dvd_left ⟨P.a, mul_comm _ _⟩

theorem parameter_congruence : P.e ∣ P.K - T.u * T.v := by
  apply P.e_coprime_b.dvd_of_dvd_mul_right
  exact ⟨-(T.v + T.u * P.a), by linear_combination P.quotient_eq + T.u * P.hres⟩

theorem e_coprime_K : IsCoprime P.e P.K := by
  obtain ⟨m, hm⟩ := P.parameter_congruence
  have h : IsCoprime P.e (P.K + P.e * (-m)) := by
    rw [mul_neg, ← hm, show P.K + -(P.K - T.u * T.v) = T.u * T.v by ring]
    exact P.e_coprime_u.symm.mul_right P.e_coprime_v.symm
  exact h.of_add_mul_left_right

/-- The companion to the congruence modulo v in A4.52. -/
theorem secondary : T.u ∣ T.N * P.K ^ 2 - T.v ^ 3 * P.e := by
  apply P.e_coprime_u.dvd_of_dvd_mul_left
  refine ⟨T.v * T.u * (T.u ^ 2 - 2 * T.v * P.e) - P.K ^ 2 * P.b, ?_⟩
  linear_combination P.K ^ 2 * P.residue_eq +
    T.v * (P.K * P.b + (T.u ^ 2 - T.v * P.e)) * P.quotient_eq

/-- The two intermediate quotients with their exact integral witnesses. -/
theorem first_pair (Q : Positive T.dual) (hu : 0 < T.u) :
    (T.u ∣ P.e * Q.e * Q.K - P.K ^ 2) ∧ (T.v ∣ P.e * Q.e * P.K + Q.K ^ 2) := by
  have h₁ := Q.congruence
  have h₂ := Q.secondary
  simp only [Target.dual, if_pos hu.le, abs_of_pos hu, neg_dvd] at h₁ h₂
  constructor
  · apply T.huN.dvd_of_dvd_mul_left
    obtain ⟨a, ha⟩ := h₁
    obtain ⟨b, hb⟩ := P.secondary
    exact ⟨P.e * a - b, by linear_combination P.e * ha - hb⟩
  · apply T.hvN.dvd_of_dvd_mul_left
    obtain ⟨a, ha⟩ := P.congruence
    obtain ⟨b, hb⟩ := h₂
    exact ⟨Q.e * a + b, by linear_combination Q.e * ha + hb⟩

theorem opposite_congruences (Q : Positive T.dual) (hu : 0 < T.u) :
    ∃ h j : ℤ, P.e * Q.e * Q.K - P.K ^ 2 = T.u * h ∧
      P.e * Q.e * P.K + Q.K ^ 2 = T.v * j ∧
      P.e ∣ h * j + P.K * Q.K ^ 2 ∧ Q.e ∣ h * j - P.K ^ 2 * Q.K := by
  obtain ⟨⟨h, hh⟩, ⟨j, hj⟩⟩ := P.first_pair Q hu
  refine ⟨h, j, hh, hj, ?_⟩
  let W := P.e * Q.e * P.K * Q.K + Q.K ^ 3 - P.K ^ 3
  have hprod : T.u * T.v * (h * j) + P.K ^ 2 * Q.K ^ 2 = P.e * Q.e * W := by
    dsimp only [W]
    linear_combination -(T.v * j) * hh - (P.e * Q.e * Q.K - P.K ^ 2) * hj
  constructor
  · apply (P.e_coprime_u.symm.mul_right P.e_coprime_v.symm).dvd_of_dvd_mul_left
    obtain ⟨m, hm⟩ := P.parameter_congruence
    exact ⟨Q.e * W - m * P.K * Q.K ^ 2, by
      linear_combination hprod - P.K * Q.K ^ 2 * hm⟩
  · have hc := Q.e_coprime_u
    have hd := Q.e_coprime_v
    have he := Q.parameter_congruence
    simp only [Target.dual, if_pos hu.le, abs_of_pos hu, IsCoprime.neg_left_iff] at hc hd he
    apply (hd.symm.mul_right hc.symm).dvd_of_dvd_mul_left
    obtain ⟨m, hm⟩ := he
    exact ⟨P.e * W - m * P.K ^ 2 * Q.K, by
      linear_combination hprod - P.K ^ 2 * Q.K * hm⟩

end Positive

end Brocard.Draft.UnitHeight
