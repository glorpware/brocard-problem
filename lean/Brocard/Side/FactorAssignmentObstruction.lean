import Mathlib.Data.Nat.Basic

/-! Claim N4.49.
# A small congruent cofactor is one

This auxiliary source proves only the final small-residue implication in
N4.47. The factorial valuations, the free-column calculation, and the
infinite-family inequalities are not formalized here.
Draft: no pinned Lean build or axiom audit is claimed.
-/

namespace Brocard.FactorAssignmentObstruction

theorem small_congruent_one {u V m : ℕ} (hu : u ≤ V) (hV : V < m)
    (hcong : u % m = 1) : u = 1 := by
  rw [Nat.mod_eq_of_lt (lt_of_le_of_lt hu hV)] at hcong
  exact hcong

end Brocard.FactorAssignmentObstruction
