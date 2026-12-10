import Mathlib.GroupTheory.OrderOfElement

/-! Claim R4.27. Two scalar classes return to the identity simultaneously
exactly at multiples of the least common multiple of their orders. -/

namespace Brocard.FactorialPell

/-- Two scalar classes return to the identity simultaneously exactly at
multiples of the least common multiple of their orders. -/
theorem simultaneous_return {G H : Type*} [Monoid G] [Monoid H]
    (u : G) (v : H) (j : ℕ) :
    (u, v) ^ j = 1 ↔ Nat.lcm (orderOf u) (orderOf v) ∣ j := by
  rw [← orderOf_dvd_iff_pow_eq_one, Prod.orderOf_mk]

end Brocard.FactorialPell
