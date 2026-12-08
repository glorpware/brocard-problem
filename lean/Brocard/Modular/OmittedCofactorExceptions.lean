import Mathlib.Data.Nat.Factorial.Basic

/-! Claim B8.31. Seven exceptional indices from the omitted-cofactor scan
admit a common nonsquare certificate modulo 457. -/

namespace Brocard.PrimeMatrix

private def exceptionalResidues : List Nat := [264, 221, 250, 320, 210, 132, 296]

set_option maxRecDepth 4096 in
private theorem squares_avoid_exceptional_residues :
    ∀ a : Fin 457, a.val ^ 2 % 457 ∉ exceptionalResidues := by decide

/-- A single modulus excludes a square successor at each of these seven factorials. -/
theorem omitted_cofactor_exceptions {n : Nat}
    (hn : n = 6 ∨ n = 10 ∨ n = 48 ∨ n = 49 ∨ n = 54 ∨ n = 78 ∨ n = 79)
    (m : Nat) : n.factorial + 1 ≠ m ^ 2 := by
  have hres : (n.factorial + 1) % 457 ∈ exceptionalResidues := by
    rcases hn with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  intro heq
  rw [heq, Nat.pow_mod] at hres
  exact squares_avoid_exceptional_residues ⟨m % 457, Nat.mod_lt _ (by decide)⟩ hres

end Brocard.PrimeMatrix
