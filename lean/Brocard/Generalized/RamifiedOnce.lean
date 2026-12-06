import Mathlib

/-!
Claim J5.2: if the odd prime q divides u − v but not u, then u^q − v^q gains exactly one q.
-/

namespace Brocard.EqualPowers

/-- The ramified odd prime contributes exactly one extra valuation. -/
theorem ramified_prime_once {q : ℕ} (hq : q.Prime) (ho : Odd q)
    {u v : ℤ} (hd : (q : ℤ) ∣ u-v) (hu : ¬(q : ℤ) ∣ u) :
    emultiplicity (q : ℤ) (u^q-v^q) = emultiplicity (q : ℤ) (u-v) + 1 := by
  simpa [Nat.Prime.emultiplicity_self hq] using Int.emultiplicity_pow_sub_pow hq ho hd hu q

end Brocard.EqualPowers
