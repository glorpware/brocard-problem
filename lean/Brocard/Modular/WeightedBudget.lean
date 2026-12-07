import Mathlib

/-!
Claim B8.17: the integer arithmetic behind the weighted omission certificate.
The bounds on the omitted product and their parity-check proof are not
formalized by this declaration. Draft: pinned toolchain not available.
-/

namespace Brocard.PrimeMatrix

/-- If b is positive, N = b² - b, and bL ≤ E for a positive L,
then E² ≤ NL² is impossible. -/
theorem weighted_budget_exclusion {N E b L : ℕ}
    (hb : 0 < b) (hL : 0 < L)
    (hN : N + b = b^2) (hprod : b*L ≤ E)
    (hbudget : E^2 ≤ N*L^2) : False := by
  have hn : N < b^2 := by omega
  have hp : 0 < L^2 := by positivity
  have hlt : N*L^2 < b^2*L^2 := Nat.mul_lt_mul_of_pos_right hn hp
  have hle : b^2*L^2 ≤ E^2 := by
    rw [← Nat.mul_pow]
    exact Nat.pow_le_pow_left hprod 2
  exact (not_lt_of_ge (hle.trans hbudget)) hlt

end Brocard.PrimeMatrix
