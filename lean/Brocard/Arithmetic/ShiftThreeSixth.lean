import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.ShiftPrimeTest

/-!
Claim A10.7: for n ≥ 7, m + 3 is never a sixth power.
-/

namespace Brocard.RootShift

/-- An integral square branch at shift 3 survives modulo every smooth
modulus, yet already the cube test at 7 rules out sixth powers. -/
theorem shift_three_not_sixth {n m : ℕ} (hn : 7≤n) (h : Brocard.IsSolution n m)
    (z : ℤ) : z^6 ≠ (m:ℤ)+3 := by
  intro he
  letI : Fact (Nat.Prime 7) := ⟨by decide⟩
  have hs : (z^3)^2=(m:ℤ)+3 := by rw [←pow_mul]; exact he
  have hb := prime_branches (p:=7) hn h hs
  push_cast at hb
  have valid : ∀ y : ZMod 7, ¬(y^3)^2 = 3-1 ∧ ¬(y^3)^2 = 3+1 := by decide
  exact hb.elim (valid (z:ZMod 7)).1 (valid (z:ZMod 7)).2

end Brocard.RootShift
