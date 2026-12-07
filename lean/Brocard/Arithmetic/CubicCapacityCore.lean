import Mathlib

/-!
Claim A8.27: the size inequalities of A8.20 from the cube and linear
divisibility statements. The prime-product divisibility bridge is
not included in this theorem. Draft, not built or axiom-audited.
-/

namespace Brocard.LargeExponent

theorem cubic_capacity_core {N u v C D : ℕ} (hu : 2 ≤ u) (hv : 0 < v)
    (hC : 0 < C) (hN : N = u ^ 3 * v)
    (hadj : v = u ^ 3 + 1 ∨ v + 1 = u ^ 3)
    (hc : u ^ 3 ∣ C) (hd : D ∣ u + 1 ∨ D ∣ u - 1) :
    N ≤ 2 * C ^ 2 ∧ D ^ 6 ≤ 128 * N := by
  have hcup : u ^ 3 ≤ C := Nat.le_of_dvd hC hc
  have hpos : 0 < u ^ 3 := pow_pos (by omega : 0 < u) _
  have hvup : v ≤ 2 * u ^ 3 := by
    rcases hadj with h | h <;> omega
  have hvlo : u ^ 3 ≤ 2 * v := by
    rcases hadj with h | h <;> omega
  have hdup : D ≤ 2 * u := by
    rcases hd with h | h
    · have hh := Nat.le_of_dvd (by omega : 0 < u + 1) h
      omega
    · have hh := Nat.le_of_dvd (by omega : 0 < u - 1) h
      omega
  constructor
  · calc
      N = u ^ 3 * v := hN
      _ ≤ u ^ 3 * (2 * u ^ 3) := Nat.mul_le_mul_left _ hvup
      _ = 2 * (u ^ 3) ^ 2 := by ring
      _ ≤ 2 * C ^ 2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hcup _)
  · calc
      D ^ 6 ≤ (2 * u) ^ 6 := Nat.pow_le_pow_left hdup _
      _ = 64 * (u ^ 3 * u ^ 3) := by ring
      _ ≤ 64 * (u ^ 3 * (2 * v)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hvlo)
      _ = 128 * N := by rw [hN]; ring

end Brocard.LargeExponent
