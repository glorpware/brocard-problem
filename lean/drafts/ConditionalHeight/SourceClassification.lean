-- --- Imports --- --

import drafts.ConditionalHeight.Classification
import drafts.ConditionalHeight.Upstream

/-!
Claim E8. Assuming H, the natural solutions of n! + 1 = m² are exactly
(4, 5), (5, 11) and (7, 71).

Uncompiled test of the complete composition using an external proof term for H.
The source proof, adapter and classification all need verification in the same
environment. This optional file has no place in the checked Brocard imports.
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
