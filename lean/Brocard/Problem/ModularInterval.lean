import Brocard.Problem.Statement

/-! Claim P4.1. A modular witness for an excluded factorial index. -/

namespace Brocard

/-- A nonzero negative square modulo a prime congruent to three modulo four
excludes the index. The factorial residue may be supplied modulo a multiple
of the witness prime. -/
theorem modular_negative_square_excludes {n m f M p w : ℕ}
    (hfac : n.factorial % M = f) (hpM : p ∣ M) (hp : p.Prime)
    (h4 : p % 4 = 3) (hw : w % p ≠ 0) (hcert : (f + 1 + w * w) % p = 0) :
    ¬ IsSolution n m := by
  letI : Fact p.Prime := ⟨hp⟩
  intro hsol
  have hf : (n.factorial : ZMod p) = (f : ZMod p) := by
    apply (ZMod.natCast_eq_natCast_iff' _ _ _).2
    rw [← hfac, Nat.mod_mod_of_dvd _ hpM]
  have hnonzero : (w : ZMod p) ≠ 0 := fun hz =>
    hw (Nat.mod_eq_zero_of_dvd ((ZMod.natCast_eq_zero_iff w p).1 hz))
  have hres := (ZMod.natCast_eq_zero_iff (f + 1 + w * w) p).2
    (Nat.dvd_of_mod_eq_zero hcert)
  push_cast at hres
  have hs : (n.factorial : ZMod p) + 1 = (m : ZMod p) ^ 2 := by
    simpa only [Nat.cast_add, Nat.cast_one, Nat.cast_pow] using
      congrArg (fun a : ℕ => (a : ZMod p)) (show n.factorial + 1 = m ^ 2 from hsol)
  rw [hf] at hs
  have hneg : (m : ZMod p) ^ 2 = -(w : ZMod p) ^ 2 := by
    linear_combination hres - hs
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_sq' hnonzero hneg h4

end Brocard
