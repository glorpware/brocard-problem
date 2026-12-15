import drafts.SupportConvergent
import drafts.SupportLattice

/-!
Claim B8.130. For an integer s with |s| ≤ R, assume M divides
T(s-C) for some T > 0 satisfying 2R T² < M. A convergent of C/M
recovers s and no other integer in the range passes the same test.

Uncompiled draft. The smallest T and its interpretation as the product
of the incorrectly guessed prime powers are treated in the text.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem recover_integer {M R C s T : ℤ}
    (ht : 0 < T) (hs : |s| ≤ R) (hb : 2 * R * T ^ 2 < M) (hd : M ∣ T * (s - C)) :
    ∃ i : ℕ, (C : ℚ) - M * ((C : ℝ) / M).convergent i = (s : ℚ) := by
  have hv : M ∣ T * s - C * T := by rw [show T * s - C * T = T * (s - C) by ring]; exact hd
  have hsize : 2 * T * |T * s| < M := by
    rw [abs_mul, abs_of_pos ht]
    linarith only [hb, mul_le_mul_of_nonneg_left hs (sq_nonneg T)]
  obtain ⟨i, hi⟩ := recover_slope ht hsize hv
  refine ⟨i, hi.trans ?_⟩
  have ht' : (T : ℚ) ≠ 0 := by exact_mod_cast ht.ne'
  rw [Int.cast_mul]
  field_simp

theorem unique_integer {M R C s t u v : ℤ} (hu : 0 < u) (hv : 0 < v)
    (hs : |s| ≤ R) (ht : |t| ≤ R)
    (hb : 2 * R * u ^ 2 < M) (hc : 2 * R * v ^ 2 < M)
    (hd : M ∣ u * (s - C)) (he : M ∣ v * (t - C)) : s = t := by
  have hz : 0 < max u v := hu.trans_le (le_max_left _ _)
  have hh : 2 * R * max u v ^ 2 < M := by
    rcases le_total u v with h | h
    · rwa [max_eq_right h]
    · rwa [max_eq_left h]
  have ha : |u * s| ≤ R * max u v := by
    rw [abs_mul, abs_of_pos hu, mul_comm R]
    exact mul_le_mul (le_max_left _ _) hs (abs_nonneg _) hz.le
  have ha' : |v * t| ≤ R * max u v := by
    rw [abs_mul, abs_of_pos hv, mul_comm R]
    exact mul_le_mul (le_max_right _ _) ht (abs_nonneg _) hz.le
  have hh' : 2 * max u v * (R * max u v) < M := by linarith only [hh]
  have hd' : M ∣ u * s - C * u := by rw [show u * s - C * u = u * (s - C) by ring]; exact hd
  have he' : M ∣ v * t - C * v := by rw [show v * t - C * v = v * (t - C) by ring]; exact he
  have h := rectangle_unique (x := u) (u := v) hh' (by rw [abs_of_pos hu]; exact le_max_left _ _)
    (by rw [abs_of_pos hv]; exact le_max_right _ _) ha ha' hd' he'
  apply mul_left_cancel₀ (mul_ne_zero hu.ne' hv.ne')
  linarith only [h]

end Brocard.Draft.Support
