import Brocard.Problem.Statement

/-!
Claim P1: (4, 5), (5, 11) and (7, 71) solve n! + 1 = m².
-/

namespace Brocard

theorem known_solutions : IsSolution 4 5 ∧ IsSolution 5 11 ∧ IsSolution 7 71 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num [IsSolution, Nat.factorial_succ]

end Brocard
