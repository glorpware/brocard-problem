import Mathlib

/-!
Claim A4.82. Complementary assignments force G² + B² + 1 = 3 G B.
The representative of norm N in the resulting square lattice has
minimum height.

Uncompiled draft. The sign and the two integral coordinates are given
by their cleared equations. Interpreting the descent as a complete list
of block assignments is left to the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

private theorem descent_aux (n : ℕ) {G B : ℤ} (hB : 0 < B) (hG : B < G)
    (hbound : B ≤ (n : ℤ)) (h₁ : G ∣ B ^ 2 + 1) (h₂ : B ∣ G ^ 2 + 1) :
    G ^ 2 + B ^ 2 + 1 = 3 * G * B := by
  induction n generalizing G B with
  | zero => omega
  | succ n ih =>
    by_cases hb : B = 1
    · subst B
      have hg := Int.le_of_dvd (by norm_num) h₁
      have : G = 2 := by norm_num at hg; omega
      rw [this]
      norm_num
    obtain ⟨D, hD⟩ := h₁
    have hgp : 0 < G := by omega
    have hd : 0 < D := pos_of_mul_pos_right (by rw [← hD]; positivity) hgp.le
    have hdB : D < B := by
      apply lt_of_mul_lt_mul_left _ hgp.le
      nlinarith only [hD, mul_le_mul_of_nonneg_right (show B + 1 ≤ G by omega) hB.le,
        show 1 < B by omega]
    have h₃ : B ∣ D ^ 2 + 1 := by
      obtain ⟨r, hr⟩ := h₂
      refine ⟨r * D ^ 2 - B * (B ^ 2 + 2), ?_⟩
      calc
        _ = (G ^ 2 + 1) * D ^ 2 - (G * D) ^ 2 + 1 := by ring
        _ = _ := by rw [hr, ← hD]; ring
    have h₄ : D ∣ B ^ 2 + 1 := ⟨G, hD.trans (mul_comm _ _)⟩
    have hstep := ih hd hdB (by omega) h₃ h₄
    have hs : G + D = 3 * B := by
      apply mul_right_cancel₀ hd.ne'
      nlinarith only [hstep, hD]
    nlinarith only [hD, congrArg (fun z : ℤ => G * z) hs]

theorem complement_invariant {G B : ℤ} (hB : 0 < B) (hG : B < G)
    (h₁ : G ∣ B ^ 2 + 1) (h₂ : B ∣ G ^ 2 + 1) :
    G ^ 2 + B ^ 2 + 1 = 3 * G * B :=
  descent_aux B.toNat hB hG (by omega) h₁ h₂

private theorem lattice_height {u v x y N : ℤ} (hN : 0 < N)
    (hnorm : u ^ 2 + v ^ 2 = N) (hx : x ≠ 0)
    (hdot : N ∣ u * x + v * y) (hdet : N ∣ u * y - v * x) :
    u ≤ max |x| |y| := by
  obtain ⟨a, ha⟩ := hdot
  obtain ⟨b, hb⟩ := hdet
  have ex : x = a * u - b * v := by
    apply mul_left_cancel₀ hN.ne'
    calc
      _ = (u * x + v * y) * u - (u * y - v * x) * v := by rw [← hnorm]; ring
      _ = _ := by rw [ha, hb]; ring
  have ey : y = a * v + b * u := by
    apply mul_left_cancel₀ hN.ne'
    calc
      _ = (u * x + v * y) * v + (u * y - v * x) * u := by rw [← hnorm]; ring
      _ = _ := by rw [ha, hb]; ring
  by_contra! hlt
  have hxu : |x| < |u| := lt_of_lt_of_le ((le_max_left _ _).trans_lt hlt) (le_abs_self u)
  have hyu : |y| < |u| := lt_of_lt_of_le ((le_max_right _ _).trans_lt hlt) (le_abs_self u)
  by_cases h : a = 0
  · have h' : b ≠ 0 := by intro h'; simp [h, h'] at ex; exact hx ex
    rw [ey, h, zero_mul, zero_add, abs_mul] at hyu
    exact hyu.not_ge (le_mul_of_one_le_left (abs_nonneg _) (by
      have := abs_pos.mpr h'; omega))
  by_cases h' : b = 0
  · rw [ex, h', zero_mul, sub_zero, abs_mul] at hxu
    exact hxu.not_ge (le_mul_of_one_le_left (abs_nonneg _) (by
      have := abs_pos.mpr h; omega))
  have hs : 2 ≤ a ^ 2 + b ^ 2 := by
    have ha' : 0 < a ^ 2 := sq_pos_of_ne_zero h
    have hb' : 0 < b ^ 2 := sq_pos_of_ne_zero h'
    omega
  have eq : x ^ 2 + y ^ 2 = N * (a ^ 2 + b ^ 2) := by
    rw [ex, ey, ← hnorm]
    ring
  nlinarith only [mul_le_mul_of_nonneg_left hs hN.le, eq, hnorm, sq_nonneg v,
    sq_lt_sq.mpr hxu, sq_lt_sq.mpr hyu]

/-- A square root of minus one gives a square lattice. -/
theorem complement_minimum {T N s u v x y : ℤ} (hN : 0 < N)
    (ht : 3 ≤ T) (hs : s ^ 2 = 1) (hT : T ^ 2 + 1 = 5 * N)
    (hu : 5 * u = 2 * T + s) (hv : 5 * v = 2 - s * T)
    (hx : x ≠ 0) (hxy : N ∣ x - T * y) :
    max |u| |v| = u ∧ u ≤ max |x| |y| ∧ 4 * N = 5 * u ^ 2 - 2 * s * u + 1 := by
  have hmax : max |u| |v| = u := by
    have hb : 0 < u ∧ -u ≤ v ∧ v ≤ u := by
      rcases sq_eq_one_iff.mp hs with h | h <;> rw [h] at hu hv <;> omega
    rw [abs_of_pos hb.1, max_eq_left (abs_le.mpr hb.2)]
  refine ⟨hmax, ?_⟩
  have hr : u - T * v = s * N := by
    have h := congrArg (fun z : ℤ => T * z) hv
    have h' := congrArg (fun z : ℤ => s * z) hT
    nlinarith only [h, h', hu]
  have hnorm : u ^ 2 + v ^ 2 = N := by
    apply mul_left_cancel₀ (show (25 : ℤ) ≠ 0 by decide)
    calc
      _ = (5 * u) ^ 2 + (5 * v) ^ 2 := by ring
      _ = (4 + s ^ 2) * (T ^ 2 + 1) := by rw [hu, hv]; ring
      _ = _ := by rw [hs, hT]; ring
  constructor
  · apply lattice_height hN hnorm hx
    · rw [show u * x + v * y = u * (x - T * y) + T * y * (u - T * v) +
          v * y * (T ^ 2 + 1) by ring, hr, hT]
      exact dvd_add (dvd_add (hxy.mul_left _) ((dvd_mul_left _ _).mul_left _))
        ((dvd_mul_left _ _).mul_left _)
    · rw [show u * y - v * x = y * (u - T * v) - v * (x - T * y) by ring, hr]
      exact dvd_sub ((dvd_mul_left _ _).mul_left _) (hxy.mul_left _)
  · have hz : 2 * v = 1 - s * u := by
      nlinarith only [hv, hs, congrArg (fun z : ℤ => s * z) hu]
    calc
      _ = 4 * u ^ 2 + (2 * v) ^ 2 := by rw [← hnorm]; ring
      _ = 4 * u ^ 2 + (1 - 2 * s * u + s ^ 2 * u ^ 2) := by rw [hz]; ring
      _ = _ := by rw [hs]; ring

end Brocard.Draft.UnitHeight.Pair
