import Mathlib

/-!
Claim A6.10: if F ≥ 0, L < 3F and k·F ≤ L, then k ≤ 2. This is the last step of the index
argument; the inequality L < 3F is assumed, not proved.
-/

namespace Brocard

/-- A purely real final step in the index argument. F denotes log(t²−1),
and L denotes log(n!). The mass estimate gives the strict inequality. -/
theorem index_le_two {F L : ℝ} {k : ℕ} (hpos : 0 ≤ F)
    (hmass : L < 3*F) (hgrowth : (k : ℝ)*F ≤ L) : k ≤ 2 := by
  by_contra h
  have hk : (3 : ℝ) ≤ k := by exact_mod_cast (show 3 ≤ k by omega)
  linarith [mul_le_mul_of_nonneg_right hk hpos]

end Brocard
