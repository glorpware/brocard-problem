import Mathlib

/-!
Claim A8.38: finite rational majorants of the small-prime progression sums.
This uses an ordinary kernel decision proof attempt, not native evaluation.
Draft: the decision proof has not been run.
-/

namespace Brocard.OddCapacity

def smallPrimeWeight (p : ℕ) : ℚ :=
  (7 : ℚ) * (↑(Nat.log 2 p + 1) : ℚ) / (10 * (↑(p - 1) : ℚ))

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem low_prime_rational_certificate (q : ℕ)
    (hq : q = 5 ∨ q = 7 ∨ q = 11 ∨ q = 13) :
    (∑ p ∈ (Finset.range 1025).filter
        (fun p => p.Prime ∧ (p = q ∨ q ∣ p - 1)), smallPrimeWeight p) < (9 : ℚ) / 5 := by
  rcases hq with rfl | rfl | rfl | rfl <;> decide

end Brocard.OddCapacity
