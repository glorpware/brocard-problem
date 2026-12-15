import Mathlib

/-!
Claim B8.99, uniqueness. Two bounded signed fractions which pass the
same lifted congruence have equal slope when M exceeds 2 A Z^(2k+1).

Uncompiled draft. The numerator b already incorporates the sign.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- Two vectors in a thin lattice rectangle are collinear. -/
theorem rectangle_unique {M R X Y x y u v : ℤ}
    (hsize : 2 * X * Y < M) (hx : |x| ≤ X) (hu : |u| ≤ X)
    (hy : |y| ≤ Y) (hv : |v| ≤ Y)
    (h₁ : M ∣ y - R * x) (h₂ : M ∣ v - R * u) : x * v = u * y := by
  have hd : M ∣ x * v - u * y := by
    obtain ⟨p, hp⟩ := h₁
    obtain ⟨q, hq⟩ := h₂
    refine ⟨x * q - u * p, ?_⟩
    linear_combination x * hq - u * hp
  have hX : 0 ≤ X := (abs_nonneg x).trans hx
  have hs : |x * v - u * y| < M := calc
    _ ≤ |x * v| + |u * y| := abs_sub _ _
    _ ≤ X * Y + X * Y := by
      rw [abs_mul, abs_mul]
      exact add_le_add (mul_le_mul hx hv (abs_nonneg _) hX)
        (mul_le_mul hu hy (abs_nonneg _) hX)
    _ = 2 * X * Y := by ring
    _ < M := hsize
  by_contra hne
  exact hs.not_ge (Int.le_of_dvd (abs_pos.mpr (sub_ne_zero.mpr hne))
    ((dvd_abs _ _).mpr hd))

private theorem lifted_box {M R Z A z b : ℤ} {k : ℕ} (hz : 0 < z)
    (hzZ : z ≤ Z) (hb : |b| ≤ A) (ht : M ∣ z ^ k * (b - R * z)) :
    |z ^ (k + 1)| ≤ Z ^ (k + 1) ∧ |z ^ k * b| ≤ A * Z ^ k ∧
      M ∣ z ^ k * b - R * z ^ (k + 1) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [abs_of_pos (pow_pos hz _)]
    exact pow_le_pow_left₀ hz.le hzZ _
  · rw [abs_mul, abs_of_pos (pow_pos hz _), mul_comm A]
    exact mul_le_mul (pow_le_pow_left₀ hz.le hzZ _) hb (abs_nonneg _)
      (pow_nonneg (hz.le.trans hzZ) _)
  · convert ht using 1
    ring

/-- With M = V^k and R the lifted residue, the signed fraction is unique. -/
theorem lifted_unique {M R Z A z w b c : ℤ} {k : ℕ}
    (hsize : 2 * A * Z ^ (2 * k + 1) < M)
    (hz : 0 < z) (hw : 0 < w) (hzZ : z ≤ Z) (hwZ : w ≤ Z)
    (hb : |b| ≤ A) (hc : |c| ≤ A)
    (h₁ : M ∣ z ^ k * (b - R * z)) (h₂ : M ∣ w ^ k * (c - R * w)) :
    z * c = w * b := by
  obtain ⟨hx, hy, hx'⟩ := lifted_box hz hzZ hb h₁
  obtain ⟨hu, hv, hu'⟩ := lifted_box hw hwZ hc h₂
  have hs : 2 * Z ^ (k + 1) * (A * Z ^ k) < M := by
    calc
      _ = 2 * A * Z ^ (2 * k + 1) := by
        rw [show 2 * k + 1 = k + (k + 1) by omega, pow_add Z k (k + 1)]
        ring
      _ < M := hsize
  have he := rectangle_unique hs hx hu hy hv hx' hu'
  apply mul_left_cancel₀ (mul_ne_zero (pow_ne_zero k hz.ne') (pow_ne_zero k hw.ne'))
  linear_combination he

end Brocard.Draft.Support
