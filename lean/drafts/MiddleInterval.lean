import drafts.MiddleSums

/-!
Claim B8.112. For a continued fraction below one, a hit on the
denominators alone forces a square. This also works at the final digit.

Uncompiled draft. The hypotheses are entirely integral. They include
the two column recurrences, the determinant and the assertion that
U / V lies between the two squared endpoints, with denominators cleared.
Constructing these columns from the continued fraction is separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

private theorem endpoint_error {V L a z x y B : ℤ}
    (hx : 0 ≤ x) (hB : 0 ≤ B) (hs : (a * y - z * x) ^ 2 = 1)
    (hV : 2 * V = z * (2 * y - B * z)) (hL : L = a * (2 * x - B * a)) :
    |2 * V * x ^ 2 - L * y ^ 2| ≤ B + 2 * x * |y - B * z| := by
  have hd : |a * y - z * x| = 1 := by
    rcases sq_eq_one_iff.mp hs with h | h <;> rw [h] <;> norm_num
  calc
    _ = |B * (a * y - z * x) ^ 2 -
        2 * (a * y - z * x) * x * (y - B * z)| := by
      rw [hV, hL]
      congr 1
      ring
    _ ≤ |B * (a * y - z * x) ^ 2| +
        |2 * (a * y - z * x) * x * (y - B * z)| := abs_sub _ _
    _ = _ := by
      rw [hs, mul_one, abs_of_nonneg hB, abs_mul, abs_mul, abs_mul, hd,
        abs_of_nonneg hx, abs_of_pos (by decide : (0 : ℤ) < 2), mul_one]

private theorem round_endpoint {U V L x y : ℤ} (hy : 0 < y)
    (he : |2 * V * x ^ 2 - L * y ^ 2| < y ^ 2) :
    (U * y ^ 2 ≤ V * x ^ 2 → 2 * U ≤ L) ∧
    (V * x ^ 2 ≤ U * y ^ 2 → L ≤ 2 * U) := by
  rw [abs_lt] at he
  have hy' : 0 ≤ y ^ 2 := (pow_pos hy 2).le
  constructor
  · intro hle
    by_contra! h
    have hl : L + 1 ≤ 2 * U := by omega
    linarith only [he.2, hle, mul_le_mul_of_nonneg_right hl hy']
  · intro hle
    by_contra! h
    have hl : 2 * U + 1 ≤ L := by omega
    linarith only [he.1, hle, mul_le_mul_of_nonneg_right hl hy']

/-- Either order of the two scaled endpoints suffices. -/
theorem denominator_certificate {U V A a b c z d w : ℤ}
    (hA : 1 ≤ A) (hz : 1 ≤ z) (hd : 0 ≤ d) (hdz : d ≤ z) (hwz : z < w)
    (ha : 0 ≤ a) (haz : a ≤ z) (hc : 0 ≤ c) (hcw : c < w)
    (hrec : w = A * z + d) (hnum : c = A * a + b)
    (hdet : (a * d - b * z) ^ 2 = 1) (hV : z * (w + d) = 2 * V)
    (hbetween :
      (V * c ^ 2 ≤ U * w ^ 2 ∧ U * (w + z) ^ 2 ≤ V * (c + a) ^ 2) ∨
      (U * w ^ 2 ≤ V * c ^ 2 ∧ V * (c + a) ^ 2 ≤ U * (w + z) ^ 2)) :
    2 * U = a * (c + b) ∧ Even A ∧
      4 * (U * V) + 1 = (a * w + b * z) ^ 2 := by
  have hAz : A ≤ A * z := by
    nlinarith only [mul_nonneg (show 0 ≤ A by omega) (show 0 ≤ z - 1 by omega)]
  have hzA : z ≤ A * z := by
    nlinarith only [mul_nonneg (show 0 ≤ A - 1 by omega) (show 0 ≤ z by omega)]
  have hleft : |2 * V * c ^ 2 - a * (c + b) * w ^ 2| < w ^ 2 := by
    have hdet₁ : (a * w - z * c) ^ 2 = 1 := by
      rw [hrec, hnum, show a * (A * z + d) - z * (A * a + b) = a * d - b * z by ring]
      exact hdet
    have he := endpoint_error (V := V) (L := a * (c + b)) hc
      (show 0 ≤ A by omega) hdet₁
      (by rw [← hV, hrec]; ring) (by rw [hnum]; ring)
    apply lt_of_le_of_lt he
    rw [show w - A * z = d by omega, abs_of_nonneg hd]
    by_cases hd0 : d = 0
    · rw [hd0, mul_zero, add_zero]
      nlinarith only [hAz, hrec, hd0, show 2 ≤ w by omega]
    · have hprod := mul_le_mul (show c ≤ w - 1 by omega) (show 2 * d ≤ w by omega)
        (show 0 ≤ 2 * d by omega) (show 0 ≤ w - 1 by omega)
      linarith only [hprod, show 0 < d by omega, show A ≤ w - d by omega]
  have hright :
      |2 * V * (c + a) ^ 2 - a * (c + b) * (w + z) ^ 2| < (w + z) ^ 2 := by
    have hdet₂ : (a * (w + z) - z * (c + a)) ^ 2 = 1 := by
      rw [hrec, hnum, show a * (A * z + d + z) - z * (A * a + b + a) =
        a * d - b * z by ring]
      exact hdet
    have he := endpoint_error (V := V) (L := a * (c + b))
      (show 0 ≤ c + a by omega) (show 0 ≤ A + 2 by omega) hdet₂
      (by rw [← hV, hrec]; ring) (by rw [hnum]; ring)
    apply lt_of_le_of_lt he
    rw [show w + z - (A + 2) * z = d - z by rw [hrec]; ring,
      abs_of_nonpos (show d - z ≤ 0 by omega)]
    have hprod := mul_le_mul (show c + a ≤ w + z - 1 by omega)
      (show 2 * -(d - z) ≤ w + z - 1 by omega)
      (show 0 ≤ 2 * -(d - z) by omega) (show 0 ≤ w + z - 1 by omega)
    linarith only [hprod, show A + 2 ≤ w + z + 1 by omega, show 3 ≤ w + z by omega]
  have h₁ := round_endpoint (U := U) (by omega : 0 < w) hleft
  have h₂ := round_endpoint (U := U) (by omega : 0 < w + z) hright
  have hU : 2 * U = a * (c + b) := by
    rcases hbetween with hl | hr
    · exact le_antisymm (h₂.1 hl.2) (h₁.2 hl.1)
    · exact le_antisymm (h₁.1 hr.1) (h₂.2 hr.2)
  refine ⟨hU, ?_⟩
  rw [hrec]
  apply square_of_sums (b := b) hdet
  · rw [hU, hnum]
    ring
  · rw [← hV, hrec]
    ring

end Brocard.Draft.Middle
