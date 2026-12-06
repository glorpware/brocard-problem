import Mathlib

/-!
Claim J5.1: distinct nonzero u, v mod r with u^q = v^q give q | r − 1.
-/

namespace Brocard.EqualPowers

/-- Distinct nonzero bases with the same prime power modulo r give
a nontrivial q-th root of unity, so q divides r-1. -/
theorem homogeneous_order_support {r q : ℕ} [Fact r.Prime] [Fact q.Prime]
    {u v : ZMod r} (hu : u ≠ 0) (hv : v ≠ 0) (hne : u ≠ v)
    (h : u^q = v^q) : q ∣ r-1 := by
  have ht : (u/v)^q = 1 := by rw [div_pow, h, div_self (pow_ne_zero _ hv)]
  have hne' : u/v ≠ 1 := fun hh => hne ((div_eq_one_iff_eq hv).mp hh)
  have ho : orderOf (u/v) = q := orderOf_eq_prime_iff.mpr ⟨ht,hne'⟩
  simpa [ho] using ZMod.orderOf_dvd_card_sub_one (div_ne_zero hu hv)

end Brocard.EqualPowers
