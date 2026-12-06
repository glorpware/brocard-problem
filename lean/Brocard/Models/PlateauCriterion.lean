import Mathlib
import Brocard.Models.SurvivalRule
import Brocard.Models.LeastRootMonotone

/-!
Claim R3.7: the least root stays exactly when a divides the quotient.
-/

namespace Brocard.RootTransport

/-- A plateau is characterized solely by divisibility of the old height. -/
theorem plateau_iff {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    firstRoot (M*a) (Nat.mul_pos hM ha) = firstRoot M hM ↔ a ∣ height M hM := by
  have hs := survival_iff (a:=a) hM (height_eq hM).symm
  constructor
  · intro e
    exact hs.mp (e ▸ (first_spec (Nat.mul_pos hM ha)).2)
  · intro hd
    exact le_antisymm (first_le (Nat.mul_pos hM ha) (first_spec hM).1 (hs.mpr hd))
      (first_mono hM ha)

end Brocard.RootTransport
