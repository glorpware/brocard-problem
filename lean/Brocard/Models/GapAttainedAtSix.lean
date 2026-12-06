import Mathlib
import Brocard.Models.CofactorGap

/-!
Claim R2.5: 71² = 7·6! + 1, so the gap bound is attained at n = 6.
-/

namespace Brocard.ExactMultiplier

/-- At index six the lower next-prime threshold is attained by a non-Brown root. -/
theorem sharp_at_six :
    (71 : ℕ)^2 = 7*(6 : ℕ).factorial+1 ∧ (7 : ℕ).Coprime (6 : ℕ).factorial ∧
      nextPrime 6=7 := by
  refine ⟨by decide, by decide, ?_⟩
  exact le_antisymm (Nat.find_min' (Nat.exists_infinite_primes (6+1))
    (by decide : 6+1 ≤ 7 ∧ Nat.Prime 7)) (next_prime_spec 6).1

end Brocard.ExactMultiplier
