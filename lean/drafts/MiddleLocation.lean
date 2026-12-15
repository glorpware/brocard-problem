import Mathlib

/-!
Claim B8.109, localization. Between two fractions with determinant
of magnitude one, the column with smaller denominator has uniquely
smallest absolute linear error below the other denominator.

Uncompiled draft. The coefficients of an arbitrary column in this
basis have opposite weak signs. Squaring the errors handles either
orientation of the two fractions.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

private theorem small_coordinates {x y e f : ℝ} (hx : 1 ≤ x ^ 2)
    (hs : x * y ≤ 0) (hneg : e * f < 0) (hsmall : |x * e + y * f| ≤ |e|) :
    x ^ 2 = 1 ∧ y = 0 := by
  have h₁ := mul_le_mul_of_nonneg_right hx (sq_nonneg e)
  have h₂ := mul_nonneg_of_nonpos_of_nonpos hs hneg.le
  have h₃ := pow_le_pow_left₀ (abs_nonneg _) hsmall 2
  rw [sq_abs, sq_abs] at h₃
  have h₄ : (y * f) ^ 2 ≤ 0 := by linarith only [h₁, h₂, h₃]
  have hyf : y * f = 0 := (sq_nonpos_iff _).mp h₄
  have hy : y = 0 := (mul_eq_zero.mp hyf).resolve_right (right_ne_zero_of_mul hneg.ne)
  refine ⟨le_antisymm ?_ hx, hy⟩
  apply le_of_mul_le_mul_right _ (sq_pos_of_ne_zero (left_ne_zero_of_mul hneg.ne))
  rw [hyf, add_zero, mul_pow] at h₃
  simpa only [one_mul] using h₃

private theorem coordinate_signs {x y z q t : ℤ} (hz : 0 < z)
    (ht : 0 < t) (htq : t < q) (he : t = x * z + y * q) :
    1 ≤ x ^ 2 ∧ x * y ≤ 0 := by
  have hq := ht.trans htq
  by_cases hy : 0 < y
  · have hx : x < 0 := by
      by_contra! hx
      have h₁ := mul_nonneg hx hz.le
      have h₂ := mul_le_mul_of_nonneg_right (show 1 ≤ y by omega) hq.le
      linarith only [h₁, h₂, he, htq]
    refine ⟨?_, mul_nonpos_of_nonpos_of_nonneg hx.le hy.le⟩
    nlinarith only [show x ≤ -1 by omega]
  · have hx : 0 < x := by
      by_contra! hx
      have h₁ := mul_nonpos_of_nonpos_of_nonneg hx hz.le
      have h₂ := mul_nonpos_of_nonpos_of_nonneg (not_lt.mp hy) hq.le
      linarith only [h₁, h₂, he, ht]
    refine ⟨?_, mul_nonpos_of_nonneg_of_nonpos hx.le (not_lt.mp hy)⟩
    nlinarith only [show 1 ≤ x by omega]

/-- Integer coordinates and their real linear error in a unimodular basis. -/
theorem column_coordinates {a z r q : ℤ} (hdet : (a * q - r * z) ^ 2 = 1)
    (p t : ℤ) (R : ℝ) :
    ∃ x y : ℤ, p = x * a + y * r ∧ t = x * z + y * q ∧
      (p : ℝ) - R * t = x * ((a : ℝ) - R * z) + y * ((r : ℝ) - R * q) := by
  let x := (a * q - r * z) * (p * q - r * t)
  let y := (a * q - r * z) * (a * t - p * z)
  have hp : p = x * a + y * r := calc
    p = p * (a * q - r * z) ^ 2 := by rw [hdet, mul_one]
    _ = _ := by dsimp [x, y]; ring
  have ht' : t = x * z + y * q := calc
    t = t * (a * q - r * z) ^ 2 := by rw [hdet, mul_one]
    _ = _ := by dsimp [x, y]; ring
  have he : (p : ℝ) - R * t = x * ((a : ℝ) - R * z) + y * ((r : ℝ) - R * q) := by
    have hp' : (p : ℝ) = (x : ℝ) * a + (y : ℝ) * r := by exact_mod_cast hp
    have ht'' : (t : ℝ) = (x : ℝ) * z + (y : ℝ) * q := by exact_mod_cast ht'
    rw [hp', ht'']
    ring
  exact ⟨x, y, hp, ht', he⟩

/-- Any integer column at least as good as the one on the short
side must equal that column, even if the candidate was not reduced. -/
theorem unique_short_column {a z r q p t : ℤ} {R : ℝ}
    (hz : 0 < z) (ht : 0 < t) (htq : t < q)
    (hdet : (a * q - r * z) ^ 2 = 1)
    (hneg : ((a : ℝ) - R * z) * (r - R * q) < 0)
    (hsmall : |(p : ℝ) - R * t| ≤ |(a : ℝ) - R * z|) :
    p = a ∧ t = z := by
  obtain ⟨x, y, hp, ht', he⟩ := column_coordinates hdet p t R
  have h := coordinate_signs hz ht htq ht'
  rw [he] at hsmall
  obtain ⟨hx, hy⟩ := small_coordinates (x := (x : ℝ)) (y := (y : ℝ))
    (by exact_mod_cast h.1) (by exact_mod_cast h.2) hneg hsmall
  have hy' : y = 0 := by exact_mod_cast hy
  have hx' : x ^ 2 = 1 := by exact_mod_cast hx
  rw [hy', zero_mul, add_zero] at hp ht'
  rcases sq_eq_one_iff.mp hx' with hx' | hx'
  · rw [hx', one_mul] at hp ht'
    exact ⟨hp, ht'⟩
  · rw [hx', neg_one_mul] at ht'
    omega

end Brocard.Draft.Middle
