import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

/-! Claim R4.28. A strictly increasing coefficient sequence with return
indices exactly the multiples of r attains its positive target at a
positive index if and only if it attains it at r. -/

namespace Brocard.FactorialPell

/-- A strictly increasing coefficient sequence with return indices exactly
the multiples of r attains its positive target at a positive index if and
only if it attains it at r. -/
theorem first_coefficient (b : ℕ → ℕ) (hb : StrictMono b) (c r : ℕ)
    (hr : 0 < r) (returns : ∀ j, c ∣ b j ↔ r ∣ j) :
    (∃ j, 0 < j ∧ b j = c) ↔ b r = c := by
  constructor
  · rintro ⟨j, hj, he⟩
    have hrj : r ∣ j := (returns j).mp (he ▸ Nat.dvd_refl c)
    have hbr : c ∣ b r := (returns r).mpr (Nat.dvd_refl r)
    have hpos : 0 < b r := lt_of_le_of_lt (Nat.zero_le (b 0)) (hb hr)
    exact le_antisymm (he ▸ hb.monotone (Nat.le_of_dvd hj hrj)) (Nat.le_of_dvd hpos hbr)
  · exact fun he => ⟨r, hr, he⟩

end Brocard.FactorialPell
