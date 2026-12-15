-- --- Imports --- --

import drafts.ConditionalHeight.Classification
import drafts.ConditionalHeight.Upstream

/-!
Claim E8.21. The natural solutions of n! + 1 = m² are exactly
(4, 5), (5, 11) and (7, 71).

Apply E8 to the proof of H in Upstream.lean. This optional file has no
extra mathematical hypothesis. See docs/research/height-verification.md
for the isolated build, statement checks and audit.
-/

set_option autoImplicit false

namespace Brocard.Draft.ConditionalHeight

-- --- End-to-end composition --- --

----------------------------------------------------------------
/-- Apply the pair classification to the external witness for H. -/
theorem pairs_from_source {n m : ℕ} :
    Brocard.IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  pairs_of_height height_from_source

----------------------------------------------------------------
/-- Target the project's definition from the Formal Conjectures statement. -/
theorem conjecture_from_source : Brocard.Conjecture :=
  conjecture_of_height height_from_source

end Brocard.Draft.ConditionalHeight
