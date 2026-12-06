import Mathlib
import Brocard.Problem.KnownSolutions

/-!
Claim H4.4: 7! + 1 and 8·9·…·14 + 1 are squares, but 14! + 1 is not.
-/

namespace Brocard.Windows

private theorem no_square_between {b q : ℕ} (hl : b^2 < q^2)
    (hu : q^2 < (b+1)^2) : False := by
  have hbq : b < q := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hl
  have hqb : q < b+1 := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hu
  omega

/-- The base factorial and its seven-term multiplier can both be one
below squares while the product fails the square test. -/
theorem seven_fourteen :
    Brocard.IsSolution 7 71 ∧ (8:ℕ).ascFactorial 7+1=4159^2 ∧
      ∀ M, ¬Brocard.IsSolution 14 M := by
  refine ⟨Brocard.known_solutions.2.2,by decide,?_⟩
  intro M h
  change (14:ℕ).factorial+1=M^2 at h
  have hl : 295259^2 < (14:ℕ).factorial+1 := by decide +kernel
  have hu : (14:ℕ).factorial+1 < (295259+1)^2 := by decide +kernel
  exact no_square_between (h ▸ hl) (h ▸ hu)

end Brocard.Windows
