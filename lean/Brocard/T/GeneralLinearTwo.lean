import Mathlib.Tactic

/-!
Claim T3.1. The rank-two general linear group order polynomial plus one
is a square at exactly one integer parameter q ≥ 2.
-/

namespace Brocard

private theorem no_square_between {a z : ℤ} (ha : 1 ≤ a)
    (hl : (a - 1) ^ 2 < z ^ 2) (hu : z ^ 2 < a ^ 2) : False := by
  rw [← sq_abs z] at hl hu
  have lower := (sq_lt_sq₀ (by omega : 0 ≤ a - 1) (abs_nonneg z)).mp hl
  have upper := (sq_lt_sq₀ (abs_nonneg z) (by omega : 0 ≤ a)).mp hu
  omega

/-- Among integers q ≥ 2 the order polynomial (q²−1)(q²−q) of GL₂,
after adding one, is an integer square precisely at q = 3. -/
theorem generalLinearTwo_square_iff (q : ℤ) (hq : 2 ≤ q) :
    (∃ m : ℤ, m ^ 2 = (q ^ 2 - 1) * (q ^ 2 - q) + 1) ↔ q = 3 := by
  constructor
  · rintro ⟨m, hm⟩
    by_cases htwo : q = 2
    · subst q
      norm_num at hm
      exact (no_square_between (a := 3) (z := m) (by decide)
        (by linarith) (by linarith)).elim
    by_contra hthree
    have hfour : 4 ≤ q := by omega
    let k := 2 * q ^ 2 - q - 1
    have hk : 1 ≤ k := by
      dsimp [k]
      nlinarith [mul_nonneg (by omega : 0 ≤ q - 1) (by omega : 0 ≤ q)]
    have hleft : (2 * m) ^ 2 - (k - 1) ^ 2 = 3 * q ^ 2 := by
      dsimp [k]
      linear_combination 4 * hm
    have hright : k ^ 2 - (2 * m) ^ 2 = (q - 3) * (q + 1) := by
      dsimp [k]
      linear_combination -4 * hm
    exact no_square_between (z := 2 * m) hk
      (by nlinarith [sq_pos_of_pos (by omega : 0 < q)])
      (by linarith [mul_pos (by omega : 0 < q - 3) (by omega : 0 < q + 1)])
  · rintro rfl
    exact ⟨7, by norm_num⟩

end Brocard
