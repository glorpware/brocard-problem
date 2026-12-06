import Brocard.Problem.Statement

/-!
Claim A1.1: for n ≥ 2, n! + 1 = m² holds exactly when n! = 4a(a + 1) and m = 2a + 1 for
some natural number a. The two factors a and a + 1 are coprime.
-/

namespace Brocard

/-- The square root is odd once n ≥ 2. -/
theorem solution_odd {n m : ℕ} (hn : 2 ≤ n) (h : IsSolution n m) : Odd m := by
  have heven : Even n.factorial :=
    even_iff_two_dvd.mpr (Nat.dvd_factorial (by decide) hn)
  have hsq : Odd (m ^ 2) := h ▸ heven.add_one
  exact (Nat.odd_pow_iff (by decide)).mp hsq

/-- Consecutive natural numbers are coprime. -/
theorem consecutive_coprime (a : ℕ) : a.Coprime (a + 1) := by
  simp

theorem solution_iff_consecutive {n m : ℕ} (hn : 2 ≤ n) :
    IsSolution n m ↔ ∃ a : ℕ, n.factorial = 4 * (a * (a + 1)) ∧ m = 2 * a + 1 := by
  constructor
  · intro h
    obtain ⟨a, ha⟩ := solution_odd hn h
    refine ⟨a, ?_, ha⟩
    unfold IsSolution at h
    have hsq : m ^ 2 = 4 * (a * (a + 1)) + 1 := by rw [ha]; ring
    omega
  · rintro ⟨a, ha, hm⟩
    unfold IsSolution
    rw [ha, hm]
    ring

end Brocard
