import Mathlib
import Brocard.Arithmetic.NeighborsNotSquare
import Brocard.Arithmetic.ConsecutiveFactors
import Brocard.Problem.BoundedClassification
import Brocard.Problem.KnownSolutions

/-!
Claim A8.7: assuming every n > 1000 has a prime p ≡ 5 (mod 8) in (n/2, n], a solution has
a square among m − 1, m + 1 exactly when (n, m) = (4, 5).
-/

namespace Brocard.QuarticDepth

/-- Complete classification after the explicit Ramaré–Rumely interval
consequence is supplied. All small cases and all other steps are internal. -/
theorem brown_square_neighbor_iff
    (primes : ∀ n : ℕ, 1000 < n → ∃ p : ℕ,
      p.Prime ∧ p % 8 = 5 ∧ p ≤ n ∧ n < 2*p) (n m : ℕ) :
    Brocard.IsSolution n m ∧ (IsSquare (m-1) ∨ IsSquare (m+1)) ↔ n = 4 ∧ m = 5 := by
  letI : Fact (Nat.Prime 5) := ⟨by decide⟩
  constructor
  · rintro ⟨h, hs⟩
    by_cases hn : n ≤ 1000
    · rcases (Brocard.pairs_up_to_1000 hn).mp h with h₄ | ⟨_,rfl⟩ | ⟨_,rfl⟩
      · exact h₄
      · have hz := factorial_neighbors_not_squares (n := 5) (r := 10) (p := 5)
            (by decide) (by decide) (by decide) (by decide)
        exact False.elim (hs.elim hz.1 hz.2)
      · have hz := factorial_neighbors_not_squares (n := 7) (r := 70) (p := 5)
            (by decide) (by decide) (by decide) (by decide)
        exact False.elim (hs.elim hz.1 hz.2)
    obtain ⟨p, hp, hc, hle, hhalf⟩ := primes n (by omega)
    letI : Fact p.Prime := ⟨hp⟩
    obtain ⟨a, ha, hm⟩ := (Brocard.solution_iff_consecutive (by omega)).mp h
    have hN : n.factorial = (2*a)*((2*a)+2) := by rw [ha]; ring
    have hi := factorial_neighbors_not_squares hN hc hle hhalf
    rcases hs with hl | hr
    · exact False.elim (hi.1 (by simpa [hm] using hl))
    · exact False.elim (hi.2 (by simpa [hm, Nat.add_assoc] using hr))
  · rintro ⟨rfl,rfl⟩
    exact ⟨Brocard.known_solutions.1, Or.inl ⟨2,rfl⟩⟩

end Brocard.QuarticDepth
