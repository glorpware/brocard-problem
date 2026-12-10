import Mathlib.NumberTheory.Pell

/-!
Claim R4.10. If a positive norm-one Pell unit has first coordinate different
from one modulo a divisor of the radicand, every positive norm-one unit in
that order has first coordinate congruent to one or to the witness.
-/

namespace Brocard.PellBlockSigns

private theorem scalar_pow_cases {d : ℤ} {L : ℕ} (hL : (d : ZMod L) = 0)
    (u : Pell.Solution₁ d) (k : ℕ) :
    ((u ^ k).x : ZMod L) = 1 ∨ ((u ^ k).x : ZMod L) = (u.x : ZMod L) := by
  have norm := congrArg (fun t : ℤ => (t : ZMod L)) u.prop_x
  push_cast at norm
  rw [hL, zero_mul, add_zero, sq] at norm
  induction k with
  | zero => simp
  | succ k ih =>
    simp only [pow_succ, Pell.Solution₁.x_mul, Int.cast_add, Int.cast_mul,
      hL, zero_mul, add_zero]
    rcases ih with h | h
    · exact Or.inr (by rw [h, one_mul])
    · exact Or.inl (by rw [h, norm])

/-- A nonidentity residue of any positive Pell unit determines both possible
scalar residues of positive units modulo a divisor of the radicand. -/
theorem scalar_alternatives {d : ℤ} {L : ℕ} (hd : 0 < d) (hns : ¬IsSquare d)
    (hL : (d : ZMod L) = 0) (w v : Pell.Solution₁ d)
    (hwx : 0 < w.x) (hwy : 0 ≤ w.y) (hvx : 0 < v.x) (hvy : 0 ≤ v.y)
    (hw : (w.x : ZMod L) ≠ 1) :
    (v.x : ZMod L) = 1 ∨ (v.x : ZMod L) = (w.x : ZMod L) := by
  obtain ⟨u, hu⟩ := Pell.IsFundamental.exists_of_not_isSquare hd hns
  obtain ⟨j, rfl⟩ := hu.eq_pow_of_nonneg hwx hwy
  obtain ⟨k, rfl⟩ := hu.eq_pow_of_nonneg hvx hvy
  have witness := (scalar_pow_cases hL u j).resolve_left hw
  rw [witness]
  exact scalar_pow_cases hL u k

end Brocard.PellBlockSigns
