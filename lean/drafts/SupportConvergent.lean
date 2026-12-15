import Mathlib

/-!
Claim B8.99, recovery. A thin lattice vector determines a continued
fraction convergent from which its signed slope can be recovered.

Uncompiled draft. The denominator of the reduced approximation can
be smaller than x. The proof uses Mathlib's Legendre theorem for this
reduced rational, also when the denominator is one.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- Recover y / x using only R, M and an index in the convergent sequence. -/
theorem recover_slope {M R x y : ℤ} (hx : 0 < x)
    (hs : 2 * x * |y| < M) (ht : M ∣ y - R * x) :
    ∃ i : ℕ, (R : ℚ) - M * ((R : ℝ) / M).convergent i = (y : ℚ) / x := by
  obtain ⟨t, ht⟩ := ht
  let p := -t
  have he : R * x - M * p = y := by
    dsimp [p]
    linear_combination -ht
  let q : ℚ := (p : ℚ) / x
  have hd : (q.den : ℤ) ≤ x := by
    apply Int.le_of_dvd hx
    dsimp only [q]
    rw [← Rat.divInt_eq_div]
    exact Rat.den_dvd _ _
  have hx' : (0 : ℝ) < x := by exact_mod_cast hx
  have hs' : (2 : ℝ) * x * |(y : ℝ)| < M := by exact_mod_cast hs
  have hM : (0 : ℝ) < M := lt_of_le_of_lt (by positivity) hs'
  have he' : (R : ℝ) * x - M * p = y := by exact_mod_cast he
  have herr : (R : ℝ) / M - (q : ℝ) = y / ((M : ℝ) * x) := by
    dsimp only [q]
    push_cast
    field_simp
    <;> first | exact he' | linear_combination he'
  have hd' : (q.den : ℝ) ≤ x := by exact_mod_cast hd
  have hdpos : (0 : ℝ) < q.den := by exact_mod_cast q.den_pos
  have hleg : |(R : ℝ) / M - q| < 1 / (2 * (q.den : ℝ) ^ 2) := calc
    _ = |(y : ℝ)| / ((M : ℝ) * x) := by
      rw [herr, abs_div, abs_of_pos (mul_pos hM hx')]
    _ < 1 / (2 * (x : ℝ) ^ 2) := by
      rw [div_lt_div_iff₀ (by positivity) (by positivity)]
      nlinarith only [mul_lt_mul_of_pos_right hs' hx']
    _ ≤ 1 / (2 * (q.den : ℝ) ^ 2) := by
      apply one_div_le_one_div_of_le (by positivity)
      gcongr
  obtain ⟨i, hi⟩ := Real.exists_rat_eq_convergent hleg
  refine ⟨i, ?_⟩
  rw [← hi]
  dsimp only [q]
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  have heq : (R : ℚ) * x - M * p = y := by exact_mod_cast he
  field_simp
  <;> first | exact heq | linear_combination heq

end Brocard.Draft.Support
