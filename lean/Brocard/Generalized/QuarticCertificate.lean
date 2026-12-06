import Mathlib

/-!
Claim J3.3: the quartic size bounds force n < 2A.
-/

namespace Brocard.GeneralPower

/-- The quartic prime-mass certificate rules out shifts in the half-index window. -/
theorem quartic_window_certificate {F A g T n : ℕ}
    (hcap : F < 4*g^4*T^2) (hg : g^4 ≤ A) (hmass : 2*n*T^2 ≤ F) :
    n < 2*A := by
  by_contra! hn
  have hle : 4*g^4 ≤ 2*n := by omega
  have h := Nat.mul_le_mul_right (T^2) hle
  omega

end Brocard.GeneralPower
