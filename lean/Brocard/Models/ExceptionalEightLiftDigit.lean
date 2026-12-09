import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
Claim R3.28. The composite step from `7! / 4 = 1260` to `8! / 4` has a
single canonical digit, although `8` does not divide the old modulus `1260`.
-/

namespace Brocard.RootTransport

private theorem eight_ring_digit (x j t : ZMod 8) :
    j + (2 * x + 1) * t + 4 * t ^ 2 = 0 ↔ t = -j * (2 * x + 5) := by
  revert x j t
  decide

/-- The exceptional factorial step at eight has its own exact canonical digit.
The finite identity modulo eight is checked by the Lean kernel. -/
theorem exceptional_eight_lift_digit {x j t : ℕ}
    (hx : x * (x + 1) = 1260 * j) (ht : t < 8) :
    10080 ∣ (x + t * 1260) * (x + t * 1260 + 1) ↔
      t = (-(j : ZMod 8) * (2 * (x : ZMod 8) + 5)).val := by
  have hpoly : (x + t * 1260) * (x + t * 1260 + 1) =
      1260 * (j + (2 * x + 1) * t + 1260 * t ^ 2) := by
    calc
      _ = x * (x + 1) + 1260 * ((2 * x + 1) * t + 1260 * t ^ 2) := by ring
      _ = _ := by rw [hx]; ring
  change 1260 * 8 ∣ (x + t * 1260) * (x + t * 1260 + 1) ↔ _
  rw [hpoly, Nat.mul_dvd_mul_iff_left (by decide : 0 < 1260)]
  have hcriterion : 8 ∣ j + (2 * x + 1) * t + 1260 * t ^ 2 ↔
      (t : ZMod 8) = -(j : ZMod 8) * (2 * (x : ZMod 8) + 5) := by
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    exact eight_ring_digit _ _ _
  rw [hcriterion]
  constructor
  · intro he
    have hv := congrArg ZMod.val he
    simpa [ZMod.val_natCast_of_lt ht] using hv
  · intro he
    rw [he, ZMod.natCast_zmod_val]

end Brocard.RootTransport
