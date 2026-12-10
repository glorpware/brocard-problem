import Brocard.V.PowerGap
import Mathlib.Data.Nat.Dist

/-!
Claim E1.2. Assuming abc, the distance from a factorial to a distinct positive
perfect power has a lower bound depending on their size, common divisor and the primes
up to the factorial index.
-/

namespace Brocard

open UniqueFactorizationMonoid

/-- Assuming abc, the distance from a factorial to a distinct positive
perfect power has a lower bound depending on their size, common divisor and the primes
up to the factorial index. -/
theorem factorial_power_gap_of_abc (habc : AbcBound) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ n m k : ℕ, 0 < m → 2 ≤ k → n.factorial ≠ m ^ k →
      let g := n.factorial.gcd (m ^ k)
      let H := max n.factorial (m ^ k)
      let a := 1 / (1 + ε)
      (g : ℝ) ^ (1 - a) * (H : ℝ) ^ (a - 1 / (k : ℝ)) /
        (C ^ a * (primorial n : ℝ)) ≤ (Nat.dist n.factorial (m ^ k) : ℝ) := by
  obtain ⟨C, hC, bound⟩ := power_gap_of_abc habc hε
  refine ⟨C, hC, ?_⟩
  intro n m k hm hk hne
  simpa only [radical_factorial_eq_primorial] using
    bound n.factorial m k (Nat.factorial_pos n) hm hk hne

end Brocard
