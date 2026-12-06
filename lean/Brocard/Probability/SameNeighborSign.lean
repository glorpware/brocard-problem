import Mathlib
import Brocard.Probability.WilsonSquareTest

/-!
Claim I3.3: the square tests of (p − 2)! + 1 and (p − 3)! + 1 modulo p agree.
-/

namespace Brocard.LocalProbability

/-- The character tests two and three steps below a prime agree. -/
theorem same_neighbor_sign {p : ℕ} [Fact p.Prime] (hp : 3 ≤ p) :
    IsSquare (((p-2).factorial : ZMod p)+1) ↔
      IsSquare (((p-3).factorial : ZMod p)+1) := by
  have h₁ := wilson_scaled (j:=1) (k:=p-2) (p:=p) (by omega)
  have h₂ := wilson_scaled (j:=2) (k:=p-3) (p:=p) (by omega)
  norm_num [Nat.factorial] at h₁ h₂
  have hne : (2 : ZMod p) ≠ 0 := by
    change ((2 : ℕ) : ZMod p) ≠ 0
    rw [Ne, ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega)
  rw [h₁, ← square_test_scaled (a:=((p-3).factorial : ZMod p)+1) hne]
  norm_num
  rw [h₂]

end Brocard.LocalProbability
