-- --- Imports --- --

import drafts.TraceClassification.Classification
import drafts.ConditionalHeight.Upstream

/-!
Claim E8.23. The natural solutions of n! + 1 = m² are
exactly (4, 5), (5, 11) and (7, 71).

Supply the trace inequality from the same cyclic estimate as E8.21.
Only this last step imports the adapted OpenAI modules.
-/

set_option autoImplicit false

namespace Brocard.Draft.TraceClassification

open Brocard.Draft.ConditionalHeight
open Brocard.Draft.ConditionalHeight.Traces

-- --- Closing the sole assumption --- --

----------------------------------------------------------------
/-- The arithmetic inequality for every eligible trace follows from E8.1 and E8.15. -/
theorem product_from_source : ProductCriterion :=
  product_of_height height_from_source

----------------------------------------------------------------
/-- Classify every natural pair, including the root. -/
theorem pairs_via_trace {n m : ℕ} :
    Brocard.IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  pairs_of_product product_from_source

----------------------------------------------------------------
/-- The original Formal Conjectures target with no additional hypothesis. -/
theorem conjecture_from_trace : Brocard.Conjecture :=
  conjecture_of_product product_from_source

end Brocard.Draft.TraceClassification
