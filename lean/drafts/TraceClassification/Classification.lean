-- --- Imports --- --

import drafts.TraceClassification.Factorial
import Brocard.Problem.CertifiedSieve

/-!
Claim E8.23. Assuming the arithmetic trace inequality,
the natural solutions of n! + 1 = m² are exactly (4, 5), (5, 11) and (7, 71).

P4 includes zero and the upper endpoint 100000. The obstruction above that
endpoint and the projection to the index set do not require an OpenAI import.
-/

set_option autoImplicit false

namespace Brocard.Draft.TraceClassification

open Brocard.Draft.ConditionalHeight
open Brocard.Draft.ConditionalHeight.Traces

-- --- A conditional classification with the original quantifiers --- --

----------------------------------------------------------------
/-- The forward direction tests just the trace 2m. P1 supplies the reverse direction. -/
theorem pairs_of_product (T : ProductCriterion) {n m : ℕ} :
    Brocard.IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) := by
  constructor
  · intro hs
    by_cases hn : n ≤ 100000
    · exact (Brocard.pairs_up_to_100000 hn).mp hs
    obtain ⟨hk, hd, ht, hf⟩ := candidate_breaks_trace (m := m) (by omega : 100000 ≤ n) hs
    exact False.elim (hf (T (2 * m) hk hd ht))
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact Brocard.known_solutions.1
    · exact Brocard.known_solutions.2.1
    · exact Brocard.known_solutions.2.2

----------------------------------------------------------------
/-- Project the three pairs to the index set, keeping the witnesses in the converse. -/
theorem conjecture_of_product (T : ProductCriterion) : Brocard.Conjecture := by
  unfold Brocard.Conjecture
  ext n
  change (∃ m : ℕ, Brocard.IsSolution n m) ↔ n ∈ ({4, 5, 7} : Set ℕ)
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨m, hm⟩
    rcases (pairs_of_product T).mp hm with h | h | h
    · exact Or.inl h.1
    · exact Or.inr (Or.inl h.1)
    · exact Or.inr (Or.inr h.1)
  · rintro (rfl | rfl | rfl)
    · exact ⟨5, Brocard.known_solutions.1⟩
    · exact ⟨11, Brocard.known_solutions.2.1⟩
    · exact ⟨71, Brocard.known_solutions.2.2⟩

----------------------------------------------------------------
/-- Only the forward implication from H to the product inequality is used. -/
theorem conjecture_via_trace (H : Height) : Brocard.Conjecture :=
  conjecture_of_product (product_of_height H)

end Brocard.Draft.TraceClassification
