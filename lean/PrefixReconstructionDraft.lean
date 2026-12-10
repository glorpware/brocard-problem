import Mathlib

/-! UNBUILT draft: elementary small-factor reconstruction step only. -/

namespace PrefixReconstructionDraft

theorem small_factor {a b m : ℕ} (h : a * b < m * m) :
    a < m ∨ b < m := by
  by_contra hn
  push_neg at hn
  have hle : m * m ≤ a * b :=
    Nat.mul_le_mul hn.1 hn.2
  exact (not_le_of_gt h) hle

theorem residue_determines_small {a b m : ℕ}
    (ha : a < m) (hb : b < m) (h : a % m = b % m) :
    a = b := by
  simpa [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] using h

#print axioms small_factor
#print axioms residue_determines_small

end PrefixReconstructionDraft
