import Mathlib

/-!
Standalone draft for WA1--WA2, 2026-12-13.
Pinned Lean 4.24.0 / Mathlib unavailable; uncompiled and outside the
registered import tree. These are elementary helper statements only.
The analytic expansion, factorial valuations, Hadamard bound and
matrix left inverse have not been formalized.
-/

namespace Brocard.WilsonPowerBudgetDraft

/-- Complementary masses sum to the support size. -/
theorem complement_mass {h r m m' : ℤ} (hh : 0 < h)
    (he : h * m + h * m' = h * r) : m + m' = r := by
  have hz : h * (m + m' - r) = 0 := by
    calc
      h * (m + m' - r) = h * m + h * m' - h * r := by ring
      _ = 0 := by rw [he, sub_self]
  rcases mul_eq_zero.mp hz with hzero | hdiff
  · exact (hh.ne' hzero).elim
  · linarith

/-- One of a relation and its complement has at most half the mass. -/
theorem half_mass (r m : ℕ) (hm : m ≤ r) :
    2 * min m (r - m) ≤ r := by
  simp only [min_def]
  split <;> omega

/-- A positive integer modulus cannot divide a nonzero determinant
whose absolute value is smaller than that modulus. -/
theorem determinant_divisor_budget (p D : ℕ) (hD : 0 < D)
    (hd : p ∣ D) : p ≤ D :=
  Nat.le_of_dvd hD hd

/-- Comparing a strictly smaller error with a denominator grid. -/
theorem grid_contradiction (F Q B : ℝ) (hF : 0 < F)
    (hQ : 0 < Q) (hB : 0 < B) (hFQ : Q ≤ F)
    (err : ℝ) (hl : B / Q ≤ err) (hu : err < B / F) :
    False := by
  have hc : B / F ≤ B / Q :=
    div_le_div_of_nonneg_left hB.le hQ hFQ
  exact (not_lt_of_ge (hc.trans hl)) hu

#print axioms complement_mass
#print axioms half_mass
#print axioms determinant_divisor_budget
#print axioms grid_contradiction

end Brocard.WilsonPowerBudgetDraft
