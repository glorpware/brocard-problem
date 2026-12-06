import Mathlib

/-!
Claim B5.3: over the field with two elements, the equations of the n = 8 character
matrix have only the zero solution. The equations are hypotheses here; that they are
the rows for n = 8 is not formalized.
-/

namespace Brocard

theorem n8_matrix_trivial (y2 y3 y5 y7 : ZMod 2) (h1 : y7 = 0) (h2 : y2 + y5 = 0)
    (h3 : y2 + y3 + y5 = 0) (h5 : y5 = 0) : y2 = 0 ∧ y3 = 0 ∧ y5 = 0 ∧ y7 = 0 := by
  have hz2 : y2 = 0 := by simpa [h5] using h2
  have hz3 : y3 = 0 := by simpa [hz2, h5] using h3
  exact ⟨hz2, hz3, h5, h1⟩

end Brocard
