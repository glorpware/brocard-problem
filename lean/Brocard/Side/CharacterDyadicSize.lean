import Mathlib

/-! Claim N4.30. Draft: the elementary interval condition used by N4.28.
This file has not been built or axiom-audited. -/

namespace Brocard.CharacterDyadic

theorem size_interval_necessary (H D E L U : ℕ)
    (hprod : D * E = H) (hpos : 0 < D) (hL : L ≤ D) (hU : D ≤ U) :
    (E < D → H < U * U) ∧ (D < E → L * L < H) := by
  constructor
  · intro h
    calc
      H = D * E := hprod.symm
      _ < D * D := Nat.mul_lt_mul_of_pos_left h hpos
      _ ≤ U * U := Nat.mul_le_mul hU hU
  · intro h
    calc
      L * L ≤ D * D := Nat.mul_le_mul hL hL
      _ < D * E := Nat.mul_lt_mul_of_pos_left h hpos
      _ = H := hprod

end Brocard.CharacterDyadic
