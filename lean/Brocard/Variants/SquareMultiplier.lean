import Mathlib

/-!
Claim H4.2: if F + 1 and r²F + 1 are squares m² and y² with r ≥ 2, then r ≥ 2m, and r = 2m
occurs.
-/

namespace Brocard.Windows

/-- The six- and four-term windows are distinct local models. A square
multiplier of a one-below-square integer has its own sharp threshold. -/
theorem square_multiplier_lower {F m r y : ℕ} (hF : F+1=m^2) (hr : 2≤r)
    (h : r^2*F+1=y^2) : 2*m≤r := by
  have hrel : y^2+r^2=(r*m)^2+1 := by
    rw [←h, mul_pow, ←hF]
    ring
  have hy : y < r*m := by
    by_contra! hle
    have ht := Nat.pow_le_pow_left hle 2
    nlinarith
  let u := r*m-1
  have hu : u+1=r*m := by dsimp [u]; omega
  have hyu : y≤u := by omega
  have hss := Nat.pow_le_pow_left hyu 2
  rw [←hu] at hrel
  have hp : 2*(r*m)≤r^2 := by nlinarith
  by_contra! hlt
  have hc := Nat.mul_lt_mul_of_pos_left hlt (by omega : 0<r)
  nlinarith

theorem square_multiplier_attained {F m : ℕ} (h : F+1=m^2) :
    (2*m)^2*F+1=(2*F+1)^2 := by
  rw [mul_pow, ←h]
  ring

end Brocard.Windows
