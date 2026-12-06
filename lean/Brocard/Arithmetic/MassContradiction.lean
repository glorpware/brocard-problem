import Mathlib

/-!
Claim A8.16: the system of real inequalities behind the prime-mass argument has no solution.
-/

namespace Brocard.OddPowers

/-- Ordered-field step for the effective cyclotomic mass test. Here L=log(n!),
z=log(n), V is the logarithm of the cyclotomic divisor, and U bounds the
reciprocal prime sum. -/
theorem mass_contradiction {n L z V U α β e : ℝ} (hn : 0<n) (ha : 0≤α)
    (hL : n*(z-1)≤L) (hV : α*L-2≤V) (hbudget : V≤z+n*U)
    (hU : U≤β*z+e) (hmargin : n*(α+e)+z+2 < n*((α-β)*z)) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hL ha, mul_le_mul_of_nonneg_left hU hn.le]

end Brocard.OddPowers
