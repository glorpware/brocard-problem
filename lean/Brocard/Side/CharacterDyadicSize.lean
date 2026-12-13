import Mathlib

/-!
Claim N4.30. For DE = H with D > 0 and L ≤ D ≤ U, E < D implies
H < U² and D < E implies L² < H.
-/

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
