import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
Claim R3.26. Exact canonical digit for a lift by a factor already dividing the
old modulus. This uses the quotient of the integer root, not just its residue.
-/

namespace Brocard.RootTransport

/-- Among the `N` canonical digits, a root has exactly the digit displayed on
the right when the growth factor `N` divides its old modulus `M`. -/
theorem composite_lift_digit {M N x j t : ℕ}
    (hM : 0 < M) (hN : 0 < N) (hNM : N ∣ M)
    (hx : x * (x + 1) = M * j) (ht : t < N) :
    M * N ∣ (x + t * M) * (x + t * M + 1) ↔
      t = (-(j : ZMod N) * (2 * (x : ZMod N) + 1)).val := by
  letI : NeZero N := ⟨hN.ne'⟩
  have hMz : (M : ZMod N) = 0 := (ZMod.natCast_eq_zero_iff M N).mpr hNM
  have hxz : (x : ZMod N) * ((x : ZMod N) + 1) = 0 := by
    have he := congrArg (fun n : ℕ ↦ (n : ZMod N)) hx
    simpa [hMz] using he
  have hpoly : (x + t * M) * (x + t * M + 1) =
      M * (j + (2 * x + 1) * t + M * t ^ 2) := by
    calc
      _ = x * (x + 1) + M * ((2 * x + 1) * t + M * t ^ 2) := by ring
      _ = _ := by rw [hx]; ring
  rw [hpoly, Nat.mul_dvd_mul_iff_left hM]
  have hcriterion : N ∣ j + (2 * x + 1) * t + M * t ^ 2 ↔
      (t : ZMod N) = -(j : ZMod N) * (2 * (x : ZMod N) + 1) := by
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    simp only [hMz, zero_mul, add_zero]
    constructor
    · intro he
      linear_combination (2 * (x : ZMod N) + 1) * he - 4 * (t : ZMod N) * hxz
    · intro he
      linear_combination (2 * (x : ZMod N) + 1) * he - 4 * (j : ZMod N) * hxz
  rw [hcriterion]
  constructor
  · intro he
    have hv := congrArg ZMod.val he
    simpa [ZMod.val_natCast_of_lt ht] using hv
  · intro he
    rw [he, ZMod.natCast_zmod_val]

end Brocard.RootTransport
