-- --- Imports --- --

import drafts.ConditionalHeight.Cyclic
import OAI.NumberTheory.Beal.SpectralBound.Inequality
import OAI.NumberTheory.Beal.Cyclic.LocalEstimate
import OAI.NumberTheory.Beal.Cyclic.Bridge

/-!
Claim E8.1. A quadratic unit of trace at least 2^36 that passes all the local tests
has total weighted gain at most one third of the logarithm of its trace plus three.

Uncompiled witness draft. Requires external OpenAI Math source at
d8a83e95f2784780115951f4e26343f0de305676. Brocard has no dependency on that
package. Compare OAI/NumberTheory/Beal/Main.lean, lines 7–9 and 36. The
source term here uses only the spectral and local parts of the Beal proof.
The conditional implication stands on its own in Cyclic.lean.
-/

set_option autoImplicit false

namespace Brocard.Draft.ConditionalHeight

open OAI.NumberTheory.Beal OAI.NumberTheory.Beal.Cyclic

-- --- External witness --- --

----------------------------------------------------------------
/-- Supply exactly the premise of height_of_cyclic from the three source modules. -/
theorem source_global : Global Shape.Local :=
  global_of_spectral @Spectral.inequality localBridge

----------------------------------------------------------------
/-- Apply the same conditional theorem to this choice of witness. -/
theorem height_from_source : Height :=
  height_of_cyclic source_global

end Brocard.Draft.ConditionalHeight
