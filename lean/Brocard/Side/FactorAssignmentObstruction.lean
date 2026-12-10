import Mathlib.Data.Nat.Basic

/-!
Claim N4.49. A natural cofactor below its modulus and congruent to one equals one. This is the scalar implication in the N4.47 refinement.
-/

namespace Brocard.FactorAssignmentObstruction

theorem small_congruent_one {u V m : ℕ} (hu : u ≤ V) (hV : V < m)
    (hcong : u % m = 1) : u = 1 := by
  rw [Nat.mod_eq_of_lt (lt_of_le_of_lt hu hV)] at hcong
  exact hcong

end Brocard.FactorAssignmentObstruction
