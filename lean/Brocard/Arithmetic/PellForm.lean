import Brocard.Problem.Statement

/-!
Claim A6.1: if n! + 1 = m² and n! = D·y², then (m, y) solves the Pell equation
x² − D·y² = 1. The splitting of n! is a hypothesis; Mathlib's Pell type is reused.
-/

namespace Brocard

theorem exists_pell_solution {n m : ℕ} {D y : ℤ} (h : IsSolution n m)
    (hfac : (n.factorial : ℤ) = D * y ^ 2) :
    ∃ s : Pell.Solution₁ D, s.x = (m : ℤ) ∧ s.y = y := by
  have hz : (n.factorial : ℤ) + 1 = (m : ℤ) ^ 2 := by
    unfold IsSolution at h
    exact_mod_cast h
  have hprop : (m : ℤ) ^ 2 - D * y ^ 2 = 1 := by linear_combination hfac - hz
  exact ⟨Pell.Solution₁.mk (m : ℤ) y hprop, Pell.Solution₁.x_mk _ _ _,
    Pell.Solution₁.y_mk _ _ _⟩

end Brocard
