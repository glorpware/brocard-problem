import Mathlib

/-!
Claim J3.2: if h > 0 and 2h ≤ n then h² divides n!.
-/

namespace Brocard.GeneralPower

/-- Two copies of the prime valuations in a small shift fit in the factorial. -/
theorem small_square_block {h n : ℕ} (hh : 0 < h) (hn : 2*h ≤ n) :
    h^2 ∣ n.factorial := by
  have hd := Nat.dvd_factorial hh (le_refl h)
  rw [pow_two]
  exact (mul_dvd_mul hd hd).trans ((Nat.factorial_mul_factorial_dvd_factorial_add h h).trans
    (Nat.factorial_dvd_factorial (by omega)))

end Brocard.GeneralPower
