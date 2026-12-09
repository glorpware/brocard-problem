import Lean

/-! Auxiliary implications for claims E1.32, E1.33 and E1.34.

Plain statements: two integer inequalities between the degree of a substitution and
its radical cost (`quadratic_budget`, `chebyshev_budget`, used for the degree barrier
of E1.32 and the quadratic lifts of E1.34); the abc inequality m² ≤ A·r² together
with r³ ≤ m gives m⁴ ≤ A³ (`cube_radical_budget`, E1.33).

This file is a standalone check of auxiliary implications. It is not imported by
`Brocard.lean`, so it is outside `lake build`, `Audit.lean`, `AuditAll.lean` and the
project check, and no claim's `formalized` status rests on it. To compile it by
hand, run `lake env lean QuadraticLiftBudgets.lean` in the `lean` folder. The theorems are
elementary steps; the claims named above have written proofs that use them. -/

namespace Brocard.NewTriples

theorem quadratic_budget (degree cost : Nat) (hn : 2 ≤ degree)
    (hcost : degree ≤ cost + 1) : degree ≤ 2 * cost := by omega

theorem chebyshev_budget (degree cost index : Nat) (hcost : degree ≤ cost + index) :
    degree ≤ index + 2 * cost := by omega

/-- The direct abc inequality and a small root radical give a fourth-power bound. -/
theorem cube_radical_budget (m r A : Nat) (hm : 0 < m)
    (habc : m ^ 2 ≤ A * r ^ 2) (hr : r ^ 3 ≤ m) : m ^ 4 ≤ A ^ 3 := by
  have h1 := Nat.pow_le_pow_left habc 3
  have h2 := Nat.pow_le_pow_left hr 2
  have h3 : m ^ 4 * m ^ 2 ≤ A ^ 3 * m ^ 2 := calc
    m ^ 4 * m ^ 2 = (m ^ 2) ^ 3 := by grind
    _ ≤ (A * r ^ 2) ^ 3 := h1
    _ = A ^ 3 * (r ^ 3) ^ 2 := by grind
    _ ≤ A ^ 3 * m ^ 2 := Nat.mul_le_mul_left _ h2
  exact Nat.le_of_mul_le_mul_right h3 (Nat.pow_pos hm)

end Brocard.NewTriples

#print axioms Brocard.NewTriples.quadratic_budget
#print axioms Brocard.NewTriples.chebyshev_budget
#print axioms Brocard.NewTriples.cube_radical_budget
