-- --- Imports --- --

import drafts.ConditionalHeight.Large
import Brocard.Problem.CertifiedSieve

/-!
Claim E8. Assuming H, the natural solutions of n! + 1 = m² are exactly
(4, 5), (5, 11) and (7, 71).

Uncompiled draft of §5. The last declaration concludes the exact imported
Formal Conjectures statement. Its only extra hypothesis is Height.
-/

set_option autoImplicit false

namespace Brocard.Draft.ConditionalHeight

-- --- From the intermediate inequality --- --

----------------------------------------------------------------
/-- Use P4 through the cutoff and the large-index contradiction above it. -/
theorem pairs_of_consecutive_bound (hcost : ConsecutiveBound) {n m : ℕ} :
    Brocard.IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) := by
  by_cases hn : n ≤ 100000
  · exact Brocard.pairs_up_to_100000 hn
  · constructor
    · intro h
      exact False.elim (no_large_of_consecutive_bound hcost (by omega : 100000 ≤ n) h)
    · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩) <;> omega

----------------------------------------------------------------
/-- Project the exact pairs onto the set of factorial indices. -/
theorem conjecture_of_consecutive_bound (hcost : ConsecutiveBound) : Brocard.Conjecture := by
  unfold Brocard.Conjecture
  ext n
  change (∃ m : ℕ, Brocard.IsSolution n m) ↔ n ∈ ({4, 5, 7} : Set ℕ)
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨m, hm⟩
    rcases (pairs_of_consecutive_bound hcost).mp hm with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr h)
  · rintro (h | h | h)
    · exact ⟨5, (pairs_of_consecutive_bound hcost).mpr (Or.inl ⟨h, rfl⟩)⟩
    · exact ⟨11, (pairs_of_consecutive_bound hcost).mpr (Or.inr (Or.inl ⟨h, rfl⟩))⟩
    · exact ⟨71, (pairs_of_consecutive_bound hcost).mpr (Or.inr (Or.inr ⟨h, rfl⟩))⟩

-- --- From H --- --

----------------------------------------------------------------
/-- Transfer the conditional ordered-pair classification to H. -/
theorem pairs_of_height (H : Height) {n m : ℕ} :
    Brocard.IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  pairs_of_consecutive_bound (cost_bound H)

----------------------------------------------------------------
/-- The Formal Conjectures statement follows from H. -/
theorem conjecture_of_height (H : Height) : Brocard.Conjecture :=
  conjecture_of_consecutive_bound (cost_bound H)

end Brocard.Draft.ConditionalHeight
