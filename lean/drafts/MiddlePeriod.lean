import Mathlib

/-!
Claim B8.113. Reflecting the half-period matrix gives a fixing matrix
with lower left entry 2V. A shorter period is impossible for coprime
U,V at a positive consecutive product greater than two.

Uncompiled draft. This covers the matrix product, determinant converse
and lower-left-entry obstruction. The word, its conjugation and the
action on the real quadratic irrational are treated in prose.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

/-- The third matrix is the transpose of the first. The last one
interchanges the columns. -/
theorem period_matrix {a b z d m U V : ℤ}
    (hU : U = a * (m * a + b)) (hV : V = z * (m * z + d)) :
    let μ := a * (m * z + d) + z * (m * a + b)
    !![a, b; z, d] * !![2 * m, 1; 1, 0] * !![a, z; b, d] *
      !![(0 : ℤ), 1; 1, 0] = !![μ, 2 * U; 2 * V, μ] := by
  intro μ
  rw [hU, hV]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_succ, μ] <;> ring

/-- A determinant of magnitude one at the prescribed denominator
automatically has positive sign. -/
theorem period_converse {U V x : ℤ}
    (h : (x ^ 2 - 4 * (U * V)) ^ 2 = 1) :
    x ^ 2 = 4 * (U * V) + 1 := by
  rcases sq_eq_one_iff.mp h with h | h
  · omega
  · exfalso
    rcases Int.even_or_odd x with ⟨k, hk⟩ | ⟨k, hk⟩ <;>
      rw [hk] at h <;> ring_nf at h <;> omega

/-- No denominator between zero and 2V can belong to a shorter
fixing word when the two factors are coprime. -/
theorem no_shorter_period {U V h x b t : ℤ} (hh : 2 ≤ h)
    (hN : U * V = h * (h + 1)) (hc : IsCoprime U V)
    (ht : 0 < t) (ht' : t < 2 * V) (hfix : U * t = V * b)
    (hdet : (x ^ 2 - b * t) ^ 2 = 1) : False := by
  have hd : V ∣ t := hc.symm.dvd_of_dvd_mul_left ⟨b, hfix⟩
  have hv : 0 < V := by omega
  have htV : t = V := by
    obtain ⟨k, hk⟩ := hd
    have h₁ : 0 < k := by
      by_contra! h
      linarith only [ht, hk, mul_nonpos_of_nonneg_of_nonpos hv.le h]
    have h₂ : k < 2 := by
      by_contra! h
      linarith only [ht', hk, mul_le_mul_of_nonneg_left h hv.le]
    rw [hk, show k = 1 by omega, mul_one]
  have hb : b = U := by
    apply mul_left_cancel₀ hv.ne'
    rw [← hfix, htV, mul_comm]
  rw [hb, htV, hN, ← sq_abs x] at hdet
  rcases le_or_gt |x| h with le | gt
  · have hle := pow_le_pow_left₀ (abs_nonneg x) le 2
    rcases sq_eq_one_iff.mp hdet with e | e <;> linarith only [e, hle, hh]
  · have hge := pow_le_pow_left₀ (show 0 ≤ h + 1 by omega)
      (show h + 1 ≤ |x| by omega) 2
    rcases sq_eq_one_iff.mp hdet with e | e <;> linarith only [e, hge, hh]

end Brocard.Draft.Middle
