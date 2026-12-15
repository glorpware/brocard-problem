import Mathlib

/-!
Claim A4.52. At or above the fourth power of the height, the positive
quotient assignments for one unit target all give the same product K e.

Uncompiled draft. The target coordinates have already been normalized
to v > 0 and |u| ≠ v. Here H can be any upper bound for both coordinates.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

structure Target where
  N : ℤ
  u : ℤ
  v : ℤ
  H : ℤ
  hu : 0 < |u|
  hv : 0 < v
  hH : 2 ≤ H
  huH : |u| ≤ H
  hvH : v ≤ H
  hne : |u| ≠ v
  hN : H ^ 4 ≤ N
  huv : IsCoprime u v
  huN : IsCoprime u N
  hvN : IsCoprime v N

/-- An accepted assignment, with witnesses for the quotient and the first congruence. -/
structure Positive (T : Target) where
  a : ℤ
  b : ℤ
  K : ℤ
  e : ℤ
  ha : 0 < a
  hb : 0 < b
  hK : 0 < K
  hab : a * b = T.N
  hres : a * e = T.v * b - T.u
  hquot : K * T.N = T.u ^ 2 * a - T.v ^ 2 * b + T.u * T.v

namespace Target

theorem pos (T : Target) : 0 < T.N :=
  lt_of_lt_of_le (pow_pos (by linarith [T.hH] : 0 < T.H) 4) T.hN

theorem slack (T : Target) : |T.u| * T.v + T.H ≤ T.H ^ 2 := by
  rcases lt_or_gt_of_ne T.hne with h | h
  · have h₁ : |T.u| ≤ T.H - 1 := by linarith [T.hvH]
    nlinarith only [mul_le_mul h₁ T.hvH T.hv.le (by linarith [T.hH])]
  · have h₁ : T.v ≤ T.H - 1 := by linarith [T.huH]
    nlinarith only [mul_le_mul T.huH h₁ T.hv.le (by linarith [T.hH])]

end Target

namespace Positive

variable {T : Target} (P : Positive T)

theorem quotient_eq : P.K * P.b = T.u ^ 2 - T.v * P.e := by
  apply mul_left_cancel₀ P.ha.ne'
  linear_combination P.K * P.hab + P.hquot + T.v * P.hres

theorem residue_eq : T.N * P.e = P.b * (T.v * P.b - T.u) := by
  rw [← P.hab, ← P.hres]
  ring

theorem e_pos : 0 < P.e := by
  rcases lt_trichotomy P.e 0 with hn | hz | hp
  · have hn' : T.N ≤ P.b * (T.u - T.v * P.b) := by
      nlinarith only [P.residue_eq, mul_le_mul_of_nonneg_left
        (show P.e ≤ -1 by omega) T.pos.le]
    have hbv : P.b ≤ T.v * P.b := by
      simpa using mul_le_mul_of_nonneg_right (show 1 ≤ T.v by linarith [T.hv]) P.hb.le
    have hu : T.u ≤ T.H := (le_abs_self _).trans T.huH
    have hsmall : P.b * (T.u - T.v * P.b) ≤ T.H ^ 2 := by
      nlinarith only [sq_nonneg (T.H - P.b),
        mul_le_mul_of_nonneg_left hbv P.hb.le,
        mul_le_mul_of_nonneg_left hu P.hb.le,
        mul_nonneg (show 0 ≤ T.H by linarith [T.hH]) P.hb.le]
    have hh : T.H ^ 2 < T.H ^ 4 := by
      have h₂ : 1 < T.H ^ 2 := by nlinarith [T.hH]
      nlinarith only [mul_lt_mul_of_pos_left h₂ (by linarith : 0 < T.H ^ 2)]
    exact (hh.not_ge (T.hN.trans (hn'.trans hsmall))).elim
  · have he : T.u = T.v * P.b := by
      have h := P.hres
      rw [hz, mul_zero] at h
      linarith
    have hbN : P.b ∣ T.N := ⟨P.a, P.hab.symm.trans (mul_comm _ _)⟩
    have hb : P.b = 1 := by
      have hunit := T.huN.isUnit_of_dvd'
        (show P.b ∣ T.u from ⟨T.v, he.trans (mul_comm _ _)⟩) hbN
      rcases Int.isUnit_iff.mp hunit with h | h
      · exact h
      · linarith [P.hb]
    rw [hb, mul_one] at he
    exact (T.hne (by rw [he, abs_of_pos T.hv])).elim
  · exact hp

theorem small : P.K * P.b < |T.u| ^ 2 := by
  rw [P.quotient_eq, sq_abs]
  exact sub_lt_self _ (mul_pos T.hv P.e_pos)

/-- One inequality at two scales supplies both size estimates. -/
theorem scale_bound {L : ℤ} (hL : 0 < L) (hLK : L ≤ P.K) :
    T.N * (L * (P.K * P.e)) < |T.u| ^ 3 * (|T.u| * T.v + L) := by
  have hb : L * P.b ≤ |T.u| ^ 2 :=
    (mul_le_mul_of_nonneg_right hLK P.hb.le).trans P.small.le
  have hpos : 0 < T.v * P.b - T.u := by rw [← P.hres]; exact mul_pos P.ha P.e_pos
  have hupper : L * (T.v * P.b - T.u) ≤ T.v * |T.u| ^ 2 + L * |T.u| := by
    nlinarith only [mul_le_mul_of_nonneg_left hb T.hv.le,
      mul_le_mul_of_nonneg_left (neg_le_abs T.u) hL.le]
  calc
    _ = P.K * P.b * (L * (T.v * P.b - T.u)) := by
      linear_combination L * P.K * P.residue_eq
    _ < |T.u| ^ 2 * (L * (T.v * P.b - T.u)) :=
      mul_lt_mul_of_pos_right P.small (mul_pos hL hpos)
    _ ≤ |T.u| ^ 2 * (T.v * |T.u| ^ 2 + L * |T.u|) :=
      mul_le_mul_of_nonneg_left hupper (sq_nonneg _)
    _ = _ := by ring

theorem bound : T.N * (P.K * P.e) < |T.u| ^ 3 * (|T.u| * T.v + 1) := by
  simpa only [one_mul] using P.scale_bound (L := 1) (by decide) (by linarith [P.hK])

theorem product_le : P.K * P.e ≤ T.v := by
  have h₃ : |T.u| ^ 3 < T.N := by
    calc
      _ ≤ T.H ^ 3 := pow_le_pow_left₀ T.hu.le T.huH _
      _ < T.H ^ 4 := by
        have h : 0 < T.H := by linarith [T.hH]
        rw [pow_succ T.H 3]
        exact lt_mul_of_one_lt_right (pow_pos h _) (by linarith [T.hH])
      _ ≤ _ := T.hN
  have h₄ : |T.u| ^ 4 ≤ T.N := (pow_le_pow_left₀ T.hu.le T.huH 4).trans T.hN
  have h : T.N * (P.K * P.e) < T.N * (T.v + 1) := by
    nlinarith only [P.bound, h₃, mul_le_mul_of_nonneg_right h₄ T.hv.le]
  have := lt_of_mul_lt_mul_left h T.pos.le
  omega

theorem congruence : T.v ∣ T.N * (P.K * P.e) + T.u ^ 3 := by
  refine ⟨T.u ^ 2 * P.b - T.v * P.e * P.b + P.e * T.u, ?_⟩
  linear_combination P.K * P.residue_eq + (T.v * P.b - T.u) * P.quotient_eq

/-- All assignments give the same representative in the interval from 1 to v. -/
theorem common_product (Q : Positive T) : P.K * P.e = Q.K * Q.e := by
  have hd : T.v ∣ T.N * (P.K * P.e - Q.K * Q.e) := by
    rw [mul_sub]
    simpa only [add_sub_add_right_eq_sub] using dvd_sub P.congruence Q.congruence
  have hsmall : |P.K * P.e - Q.K * Q.e| < T.v := by
    have hp := mul_pos P.hK P.e_pos
    have hq := mul_pos Q.hK Q.e_pos
    exact abs_lt.mpr ⟨by linarith [P.product_le, Q.product_le],
      by linarith [P.product_le, Q.product_le]⟩
  exact sub_eq_zero.mp (Int.eq_zero_of_abs_lt_dvd (T.hvN.dvd_of_dvd_mul_left hd) hsmall)

end Positive

end Brocard.Draft.UnitHeight
