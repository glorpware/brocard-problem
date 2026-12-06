import Mathlib

/-!
Claim I2.2: the width of a cell of length Q around F + 1 in square-root coordinates.
-/

namespace Brocard.Dilation

/-- Exact width of the centered interval after passage to square-root coordinates. -/
theorem sqrt_cell_width {F Q : ℝ} (hl : 0 ≤ F+1-Q/2) (hQ : 0 ≤ Q) :
    (Real.sqrt (F+1+Q/2) - Real.sqrt (F+1-Q/2)) *
    (Real.sqrt (F+1+Q/2) + Real.sqrt (F+1-Q/2)) = Q := by
  have hu : 0 ≤ F+1+Q/2 := by linarith
  nlinarith only [Real.sq_sqrt hu, Real.sq_sqrt hl]

end Brocard.Dilation
