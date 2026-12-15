-- --- Imports --- --

import drafts.ConditionalHeight.Analytic
import drafts.ConditionalHeight.Trace
import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim E8.8. Assuming H, no natural pair with n at least 100000 solves n! + 1 = m².

Uncompiled draft. The reduction uses the existing consecutive-factor equivalence A1.1.
-/

set_option autoImplicit false

namespace Brocard.Draft.ConditionalHeight

-- --- Exclusion of large indices --- --

----------------------------------------------------------------
/-- The positive factorial gap contradicts the consecutive product bound. -/
theorem no_large_of_consecutive_bound (hcost : ConsecutiveBound) {n m : ℕ}
    (hn : 100000 ≤ n) :
    ¬ Brocard.IsSolution n m := by
  intro h
  obtain ⟨a, hF, _⟩ := (Brocard.solution_iff_consecutive (by omega : 2 ≤ n)).mp h
  obtain ⟨hN, h₂, h₃⟩ := large_exponents hn hF
  have hsize := Nat.le_of_dvd hN ((Nat.prime_two.pow_dvd_iff_le_factorization hN.ne').mpr h₂)
  have hu := hcost a hsize h₃
  have hl := factorial_gap hn hF
  linarith only [hu, hl, show (0 : ℝ) ≤ n from Nat.cast_nonneg _]

----------------------------------------------------------------
/-- Supply the consecutive product bound from H. -/
theorem no_large_solution (H : Height) {n m : ℕ} (hn : 100000 ≤ n) :
    ¬ Brocard.IsSolution n m :=
  no_large_of_consecutive_bound (cost_bound H) hn

end Brocard.Draft.ConditionalHeight
