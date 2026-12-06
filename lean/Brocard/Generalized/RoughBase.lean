import Mathlib
import Brocard.Generalized.PrimeShiftCutoff

/-!
Claim J4.2: every prime factor of m exceeds n/2.
-/

namespace Brocard.PrimeShift

/-- Every prime dividing the base that is no larger than the index is the shift. -/
theorem small_prime_eq {n p q m k : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hk : 0 < k) (hqn : q ≤ n) (hqm : q ∣ m) (h : n.factorial + p = m^k) : q=p := by
  have hs := hqm.trans (dvd_pow_self m (Nat.ne_of_gt hk))
  rw [← h] at hs
  have hqp := (Nat.dvd_add_right (Nat.dvd_factorial hq.pos hqn)).1 hs
  exact ((Nat.dvd_prime hp).1 hqp).resolve_left hq.ne_one

/-- Each prime factor of the base exceeds half the factorial index. -/
theorem rough_base {n p q m k : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hk : 2 ≤ k) (hqm : q ∣ m) (h : n.factorial + p = m^k) : n < 2*q := by
  by_cases hqn : q ≤ n
  · rw [small_prime_eq hp hq (by omega) hqn hqm h]
    exact index_lt_twice hp hk h
  · omega

end Brocard.PrimeShift
