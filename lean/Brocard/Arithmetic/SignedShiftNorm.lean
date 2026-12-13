import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-!
Claim A10.72. If r² = T then both (w² − c)² − T and c² − T factor
as differences of squares over the integers.
-/

namespace Brocard.RootShift

theorem signed_shift_norm {w c r T : ℤ} (h : r ^ 2 = T) :
    (w ^ 2 - c) ^ 2 - T = (w ^ 2 - (c + r)) * (w ^ 2 - (c - r)) ∧
    c ^ 2 - T = (c + r) * (c - r) := by
  rw [← h]
  constructor <;> ring

end Brocard.RootShift
