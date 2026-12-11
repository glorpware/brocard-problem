import Mathlib

/-!
Auxiliary algebra for the sharp exponent-capacity side problem.

UNBUILT DRAFT: Lean 4.24.0/Mathlib v4.24.0 were unavailable in this environment.
This standalone file is outside the generated project imports and axiom audit.
It does not formalize prime estimates, finite certificates, factorial block
allocation, the terminal-prime mesh, or the Brocard classifications.
-/

namespace Brocard.SharpExponentCapacityDraft

/-- A normalized lower neighbor has the elementary height needed by capacity. -/
theorem normalized_lower_height (a : ℕ) (ha : 1 ≤ a) :
    a * (a + 1) ≤ 2 * a ^ 2 := by
  nlinarith

/-- At most one nonnegative lower factor can form a consecutive pair for N. -/
theorem consecutive_lower_unique {N x y : ℝ}
    (hx0 : 0 ≤ x) (hy0 : 0 ≤ y)
    (hx : x * (x + 1) = N) (hy : y * (y + 1) = N) : x = y := by
  have hprod : (x - y) * (x + y + 1) = 0 := by nlinarith
  have hpos : 0 < x + y + 1 := by linarith
  have hzero : x - y = 0 :=
    (mul_eq_zero.mp hprod).resolve_right (ne_of_gt hpos)
  linarith

/-- A terminal-product bracket transfers to a squared relative-size bracket. -/
theorem remove_product_bracket {N B Q₁ Q₂ Γ : ℝ}
    (hN : 0 ≤ N) (hQ₁ : 0 < Q₁) (hQ₂ : 0 ≤ Q₂)
    (hlo : N * Q₁ ^ 2 ≤ B ^ 2) (hhi : B ^ 2 ≤ N * Q₂ ^ 2)
    (hmesh : Q₂ ≤ Γ * Q₁) :
    N ≤ (B / Q₁) ^ 2 ∧ (B / Q₁) ^ 2 ≤ N * Γ ^ 2 := by
  have hQsq : 0 < Q₁ ^ 2 := sq_pos_of_pos hQ₁
  have hsq : Q₂ * Q₂ ≤ (Γ * Q₁) * (Γ * Q₁) :=
    mul_self_le_mul_self hQ₂ hmesh
  have hscaled := mul_le_mul_of_nonneg_left hsq hN
  rw [div_pow]
  constructor
  · exact (le_div_iff₀ hQsq).2 hlo
  · apply (div_le_iff₀ hQsq).2
    nlinarith

end Brocard.SharpExponentCapacityDraft
