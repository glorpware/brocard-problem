import Mathlib

/-!
Claim A4.83. For two assignments with smaller common product m,
the loss satisfies B < 2 H m and the modulus is below 4 H³ m⁴.

Uncompiled draft. The common product in the b factors is m after
complementing if necessary. The inequalities work for either orientation.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

private theorem diff_bound {u v X H : ℤ} (hX : 0 < X) (hu : |u| ≤ H)
    (hv : |v| ≤ H) (hne : |u| ≠ |v|) : |v * X - u| < H * (X + 1) := by
  calc
    _ ≤ |v * X| + |u| := abs_sub _ _
    _ = |v| * X + |u| := by rw [abs_mul, abs_of_pos hX]
    _ < _ := by
      rcases lt_or_gt_of_ne hne with h | h
      · nlinarith only [h, hv, mul_le_mul_of_nonneg_right hv hX.le]
      · nlinarith only [hu, mul_lt_mul_of_pos_right (h.trans_le hu) hX]

theorem side_bound {G B m V H u v : ℤ} (hB : 0 < B) (hG : B < G)
    (hm : 0 < m) (hV : 0 < V) (hH : 2 ≤ H) (hn : v ≠ 0)
    (hu : |u| ≤ H) (hv : |v| ≤ H) (hne : |u| ≠ |v|)
    (hcop : IsCoprime B G) (hunit : IsCoprime (B * m) u)
    (h₁ : G * V ∣ v * (B * m) - u) (h₂ : B * V ∣ v * (G * m) - u) :
    B < 2 * H * m ∧ G * B * (m * V) < 4 * H ^ 3 * m ^ 4 := by
  have hg : 0 < G := by omega
  have hhp : 0 < H := by omega
  have hp := mul_pos hB hm
  have h₃ : B * G ∣ v * ((B + G) * m) - u := by
    apply hcop.mul_dvd
    · rw [show v * ((B + G) * m) - u = B * (v * m) + (v * (G * m) - u) by ring]
      exact dvd_add (dvd_mul_right _ _) ((dvd_mul_right B V).trans h₂)
    · rw [show v * ((B + G) * m) - u = G * (v * m) + (v * (B * m) - u) by ring]
      exact dvd_add (dvd_mul_right _ _) ((dvd_mul_right G V).trans h₁)
  have hl : B < 2 * H * m := by
    have hpos := mul_pos (add_pos hB hg) hm
    by_cases h : v * ((B + G) * m) - u = 0
    · have h' : |v| * ((B + G) * m) ≤ H := by
        rw [← abs_of_pos hpos, ← abs_mul, sub_eq_zero.mp h]
        exact hu
      have hb : B + G ≤ H :=
        (le_mul_of_one_le_right (add_pos hB hg).le (show 1 ≤ m by omega)).trans
          ((le_mul_of_one_le_left hpos.le (by have := abs_pos.mpr hn; omega)).trans h')
      nlinarith only [hb, hg, hhp, mul_nonneg hhp.le (show 0 ≤ m - 1 by omega)]
    · have h' := Int.le_of_dvd (abs_pos.mpr h) ((dvd_abs _ _).mpr h₃)
      have hm' : (B + G) * m + 1 ≤ 2 * m * G := by
        nlinarith only [hm, mul_nonneg (show 0 ≤ G - B - 1 by omega) hm.le]
      apply lt_of_mul_lt_mul_right _ hg.le
      nlinarith only [h', diff_bound hpos hu hv hne, mul_le_mul_of_nonneg_left hm' hhp.le]
  have hd : v * (B * m) - u ≠ 0 := by
    intro h
    have hd' : B * m ∣ u := ⟨v, (sub_eq_zero.mp h).symm.trans (mul_comm _ _)⟩
    have he := Int.isUnit_iff.mp (hunit.isUnit_of_dvd hd')
    have h1 : B * m = 1 := by omega
    rw [h1, mul_one] at h
    exact hne (congrArg abs (sub_eq_zero.mp h).symm)
  have hgv : G * V ≤ H * (B * m + 1) :=
    (Int.le_of_dvd (abs_pos.mpr hd) ((dvd_abs _ _).mpr h₁)).trans
      (diff_bound hp hu hv hne).le
  have hm' : B * m + 1 ≤ 2 * H * m ^ 2 := by
    nlinarith only [hm, mul_le_mul_of_nonneg_right (show B + 1 ≤ 2 * H * m by omega) hm.le]
  refine ⟨hl, ?_⟩
  calc
    _ = G * V * (B * m) := by ring
    _ ≤ H * (2 * H * m ^ 2) * (B * m) :=
      mul_le_mul_of_nonneg_right (hgv.trans (mul_le_mul_of_nonneg_left hm' hhp.le)) hp.le
    _ < H * (2 * H * m ^ 2) * (2 * H * m * m) :=
      mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_right hl hm) (by positivity)
    _ = _ := by ring

end Brocard.Draft.UnitHeight.Pair
