import Brocard.Problem.Statement

/-!
Claim B8.109. A positive reduced fraction passes the quadratic test
exactly when its two complementary factors give neighbors. For a split
of n! / 4 this gives a solution in the project's original formulation.

Uncompiled draft. The continued fraction selects which fraction to
test. This file checks both directions of the arithmetic criterion.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

/-- The quadratic error identifies the two cross products. -/
theorem fraction_test {U V a z : ℤ} (ha : 0 < a) (hz : 0 < z)
    (hc : IsCoprime a z) :
    |V * a ^ 2 - U * z ^ 2| = a * z ↔
      ∃ r q : ℤ, U = a * r ∧ V = z * q ∧ |a * q - r * z| = 1 := by
  have hpos := mul_pos ha hz
  have he (r q : ℤ) : |z * q * a ^ 2 - a * r * z ^ 2| =
      a * z * |a * q - r * z| := by
    rw [show z * q * a ^ 2 - a * r * z ^ 2 = a * z * (a * q - r * z) by ring,
      abs_mul, abs_of_pos hpos]
  constructor
  · intro h
    have hd : a * z ∣ V * a ^ 2 - U * z ^ 2 := by
      apply (dvd_abs _ _).mp
      rw [h] <;> exact dvd_refl _
    have hU : a ∣ U := by
      apply (hc.pow_right (n := 2)).dvd_of_dvd_mul_right
      have hl : a ∣ V * a ^ 2 := dvd_mul_of_dvd_right (dvd_pow_self _ (by decide)) _
      exact (dvd_sub_right hl).mp ((dvd_mul_right a z).trans hd)
    have hV : z ∣ V := by
      apply (hc.symm.pow_right (n := 2)).dvd_of_dvd_mul_right
      have hr : z ∣ U * z ^ 2 := dvd_mul_of_dvd_right (dvd_pow_self _ (by decide)) _
      exact (dvd_sub_left hr).mp ((dvd_mul_left z a).trans hd)
    obtain ⟨r, hr⟩ := hU
    obtain ⟨q, hq⟩ := hV
    refine ⟨r, q, hr, hq, ?_⟩
    rw [hr, hq, he] at h
    exact mul_left_cancel₀ hpos.ne' (h.trans (mul_one _).symm)
  · rintro ⟨r, q, rfl, rfl, h⟩
    rw [he, h, mul_one]

/-- The test implies an actual factorial square, with no primality
or coprimality assumption on U and V. -/
theorem solution_of_fraction {n : ℕ} {U V a z : ℤ}
    (hn : (n.factorial : ℤ) = 4 * (U * V)) (ha : 0 < a) (hz : 0 < z)
    (hc : IsCoprime a z) (he : |V * a ^ 2 - U * z ^ 2| = a * z) :
    ∃ m : ℕ, IsSolution n m := by
  obtain ⟨r, q, hr, hq, hgap⟩ := (fraction_test ha hz hc).mp he
  have hs : (a * q - r * z) ^ 2 = 1 := by rw [← sq_abs, hgap, one_pow]
  have h : (n.factorial : ℤ) + 1 = ((a * q + r * z).natAbs : ℤ) ^ 2 := by
    rw [hn, hr, hq, Int.natCast_natAbs, sq_abs]
    linarith only [hs]
  refine ⟨(a * q + r * z).natAbs, ?_⟩
  unfold IsSolution
  exact_mod_cast h

end Brocard.Draft.Middle
