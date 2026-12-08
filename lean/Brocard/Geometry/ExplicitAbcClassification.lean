import Brocard.Geometry.ExplicitAbcBound
import Brocard.Geometry.FactorialAbcThreshold
import Brocard.Problem.CertifiedSieve
import Brocard.Problem.KnownSolutions

/-!
Claim E1.13. A specified bound on the abc constant at exponent 3/2
puts every Brocard index in the range of the kernel-checked finite search.
-/

namespace Brocard

/-- Close the classification once an argument excludes the tail above P4. -/
theorem conjecture_of_no_solution_above_sieve
    (htail : ∀ n m : ℕ, 100001 ≤ n → ¬ IsSolution n m) : Conjecture := by
  ext n
  change (∃ m, IsSolution n m) ↔ n ∈ ({4, 5, 7} : Set ℕ)
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨m, hs⟩
    have hn : n ≤ 100000 := by
      by_contra! h
      exact htail n m (by omega) hs
    rcases (pairs_up_to_100000 hn).mp hs with h | h | h
    · exact Or.inl h.1
    · exact Or.inr (Or.inl h.1)
    · exact Or.inr (Or.inr h.1)
  · rintro (rfl | rfl | rfl)
    · exact ⟨5, known_solutions.1⟩
    · exact ⟨11, known_solutions.2.1⟩
    · exact ⟨71, known_solutions.2.2⟩

private theorem solution_conflict {n m K : ℕ} (hn : 2 ≤ n) (hK : AbcUnitBound K)
    (hbound : 4 * K ^ 2 * 64 ^ n < n.factorial) (hs : IsSolution n m) : False :=
  Nat.lt_asymm hbound (factorial_lt_of_abc_unit_bound hK hn hs)

theorem conjecture_of_abc_unit_137979 (hK : AbcUnitBound (10 ^ 137979)) :
    Conjecture := by
  apply conjecture_of_no_solution_above_sieve
  intro n m hn
  exact solution_conflict (n := n) (m := m) (K := 10 ^ 137979)
    (Nat.le_trans (by decide : 2 ≤ 100001) hn) hK
    (explicit_factorial_abc_threshold (n := n) hn)

theorem conjecture_of_abc_half_137979 {C : ℝ} (hC : AbcHalfBound C)
    (hle : C ≤ ((10 ^ 137979 : ℕ) : ℝ)) : Conjecture :=
  conjecture_of_abc_unit_137979 (abcUnitBound_of_abcHalfBound hC hle)

/-- An admissible numerical constant gives the length of the residual search. -/
theorem solution_index_lt_of_abc_half {C : ℝ} (hC : AbcHalfBound C)
    (s : ℕ) (hle : C ≤ ((10 ^ 137979 * 39 ^ s : ℕ) : ℝ))
    {n m : ℕ} (hs : IsSolution n m) : n < 100001 + s := by
  by_contra! hn
  exact solution_conflict (n := n) (m := m) (K := 10 ^ 137979 * 39 ^ s)
    (Nat.le_trans (by decide : 2 ≤ 100001) ((Nat.le_add_right 100001 s).trans hn))
    (abcUnitBound_of_abcHalfBound hC hle)
    (explicit_factorial_abc_threshold_shift s (n := n) hn) hs

end Brocard
