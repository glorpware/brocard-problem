import Mathlib.Data.Nat.Factorial.Basic

/-!
Claim R3.30. A concrete target-bounded anchor root at target index 138 survives
four factorial transitions and first fails the fifth. The claim at indices at
most 110 does not extend to a uniform four-step lifetime bound.

Every integer comparison and divisibility assertion below is kernel-checked.
This statement does not claim that 138 is the first such target.
-/

namespace Brocard.RootTransport

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1000000 in
/-- At target 138, the least size anchor is 80. This positive, size-eligible
root survives through 84 and fails at 85, contradicting a global four-step cap. -/
theorem four_step_counterexample_at_138 :
    let x : ℕ :=
      8824195153084505919819572064341221899743825966106073977512708946209619265752502587838332831614894079999999999999999999
    ((79 : ℕ).factorial / 4) ^ 2 < (138 : ℕ).factorial / 4 ∧
    (138 : ℕ).factorial / 4 ≤ ((80 : ℕ).factorial / 4) ^ 2 ∧
    0 < x ∧ x < (80 : ℕ).factorial / 4 ∧
    0 < x * (x + 1) ∧ x * (x + 1) < (138 : ℕ).factorial / 4 ∧
    (84 : ℕ).factorial / 4 ∣ x * (x + 1) ∧
    ¬(85 : ℕ).factorial / 4 ∣ x * (x + 1) := by
  decide

end Brocard.RootTransport
