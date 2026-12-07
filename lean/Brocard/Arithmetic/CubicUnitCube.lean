import Mathlib

/-!
Claim A8.51: if m divides u³, v=u³±1, and U=w³v, the residue of U
in ZMod m is a cube. The prime-free factorization bridge is supplied
by the written proof; this theorem proves only the modular core.

Draft, not built or audited.
-/

namespace Brocard.OddCapacity

theorem cubic_unit_cube {m u w v U : ℕ} (hm : m ∣ u ^ 3)
    (hU : U = w ^ 3 * v) (hadj : v = u ^ 3 + 1 ∨ v + 1 = u ^ 3) :
    ∃ z : ZMod m, (U : ZMod m) = z ^ 3 := by
  have hz : (u : ZMod m) ^ 3 = 0 := by
    simpa only [Nat.cast_pow] using (ZMod.natCast_eq_zero_iff (u ^ 3) m).mpr hm
  have hcast : (U : ZMod m) = (w : ZMod m) ^ 3 * (v : ZMod m) := by
    simpa only [Nat.cast_mul, Nat.cast_pow] using
      congrArg (fun x : ℕ => (x : ZMod m)) hU
  rcases hadj with h | h
  · have hv : (v : ZMod m) = 1 := by
      simpa [hz] using congrArg (fun x : ℕ => (x : ZMod m)) h
    exact ⟨(w : ZMod m), by rw [hcast, hv, mul_one]⟩
  · have hh : (v : ZMod m) + 1 = 0 := by
      simpa [hz] using congrArg (fun x : ℕ => (x : ZMod m)) h
    have hv : (v : ZMod m) = -1 := by linear_combination hh
    refine ⟨-(w : ZMod m), ?_⟩
    rw [hcast, hv]
    ring

end Brocard.OddCapacity
