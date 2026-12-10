import Mathlib

/-!
Standalone proof draft for the exponent-layer capacity note. Not built or
audited in this continuation. These are elementary auxiliary statements;
they do not prove the analytic capacity estimates.
-/

namespace Brocard.ExponentCapacityDraft

/-- Any valuation at least the first factorial floor term is large at a
prime below the depth cutoff. -/
theorem small_prime_high_depth {n p k v : ℕ} (hp : 0 < p)
    (hcut : (k + 1) * p ≤ n) (hv : n / p ≤ v) : k < v := by
  have hq : k + 1 ≤ n / p := (Nat.le_div_iff_mul_le hp).2 hcut
  omega

/-- Contrapositive form, allowing an exact integer cutoff. -/
theorem capped_depth_above_cutoff {n p k v : ℕ} (hp : 0 < p)
    (hv : n / p ≤ v) (hk : v ≤ k) : n < (k + 1) * p := by
  by_contra! h
  have hlarge := small_prime_high_depth hp h hv
  omega

end Brocard.ExponentCapacityDraft
