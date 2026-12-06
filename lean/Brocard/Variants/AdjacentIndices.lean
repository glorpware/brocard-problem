import Mathlib
import Brocard.Problem.Statement
import Brocard.Variants.SquareMultiplier

/-!
Claim H4.3: if n + 1 = r² with r ≥ 2, then n and n + 1 do not both give solutions.
-/

namespace Brocard.Windows

theorem adjacent_square_multiplier {n m r y : ℕ} (hB : Brocard.IsSolution n m)
    (hr : 2≤r) (hn : n+1=r^2) : ¬Brocard.IsSolution (n+1) y := by
  change n.factorial + 1=m^2 at hB
  intro hy
  change (n+1).factorial+1=y^2 at hy
  rw [Nat.factorial_succ,hn] at hy
  have hb := square_multiplier_lower hB hr hy
  have hs : r^2 ≤ m^2 := by rw [←hn,←hB]; exact Nat.succ_le_succ (Nat.self_le_factorial _)
  nlinarith

end Brocard.Windows
