import Mathlib

/-!
Claim J1.1: if z·m^h = 1 with h > 0 then m = ±1.
-/

namespace Brocard.GeneralPower

/-- Clearing a negative exponent over the rationals forces its integer base to be a unit. -/
theorem inverse_power_unit {m z : ℤ} {h : ℕ} (hh : 0 < h)
    (he : z*m^h = 1) : m=1 ∨ m= -1 := by
  obtain ⟨r,hr⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hh)
  subst h
  apply Int.isUnit_iff.mp
  apply isUnit_of_dvd_one
  use z*m^r
  rw [← he, pow_succ]
  ring

end Brocard.GeneralPower
