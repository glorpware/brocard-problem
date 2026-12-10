import Mathlib
import Brocard.Arithmetic.LowerSquareWindow
import Brocard.Arithmetic.ShiftPrimeTest

/-!
Claim A10.45: conditional bridge for the A10 simultaneous-character investigation.

Verification scope is recorded in docs/research/A10-chebotarev-review.md.

The explicit analytic witness theorem is a hypothesis, not a new axiom. Neither
Dirichlet GRH nor Chebotarev is formalized here. The written argument establishing
that hypothesis under B3.15 is separate from this algebraic deduction.
-/

namespace Brocard.LowerGap

/-- The prime-witness input needed after A10.15. This definition supplies no proof
of the input; in particular, it does not assert an unconditional analytic bound. -/
def ExceptionalPrimeWitnessProperty : Prop :=
  ∀ p : ℕ, p.Prime → 17 ≤ p → (p % 8 = 5 ∨ p % 8 = 7) →
    ∃ q : ℕ, q.Prime ∧ q < p ∧
      ¬ IsSquare (-(p : ZMod q)) ∧
      ¬ IsSquare (-(p : ZMod q) - 2)

/-- An actual simultaneous nonresidue prime below the factorial index excludes
the specified lower-square offset. This is the lower-offset form of A10.1. -/
theorem lower_offset_excluded_of_prime {n m w s q : ℕ}
    (hq : q.Prime) (hqn : q ≤ n) (hB : Brocard.IsSolution n m)
    (hroot : m = w ^ 2 + s)
    (hminus : ¬ IsSquare (-(s : ZMod q) - 1))
    (hplus : ¬ IsSquare (-(s : ZMod q) + 1)) : False := by
  letI : Fact q.Prime := ⟨hq⟩
  have hno := Brocard.RootShift.prime_excludes hqn hB (-(s : ℤ))
    (by simpa using hminus) (by simpa using hplus)
  apply hno
  refine ⟨(w : ℤ), ?_⟩
  rw [hroot]
  push_cast
  ring

/-- A10.15 and the explicit witness property close the entire exceptional
window. All analytic content remains in the displayed argument `hwitness`. -/
theorem no_close_lower_square_of_witnesses
    (hwitness : ExceptionalPrimeWitnessProperty)
    {n m w s : ℕ} (hn : 32 ≤ n) (hB : Brocard.IsSolution n m)
    (hroot : m = w ^ 2 + s) (hs : 2 ≤ s) (hsmall : s < n) : False := by
  obtain ⟨p, j, k, hp, hsp, hhalf, hclasses, _⟩ :=
    lower_square_window hn hB hroot hs hsmall
  have hp17 : 17 ≤ p := by omega
  obtain ⟨q, hq, hqp, hfirst, hsecond⟩ := hwitness p hp hp17 hclasses
  have hqn : q ≤ n := by omega
  have hspq : (s : ZMod q) = (p : ZMod q) + 1 := by
    rw [hsp, Nat.cast_add, Nat.cast_one]
  apply lower_offset_excluded_of_prime hq hqn hB hroot
  · have heq : -(s : ZMod q) - 1 = -(p : ZMod q) - 2 := by
      rw [hspq]
      ring
    rw [heq]
    exact hsecond
  · have heq : -(s : ZMod q) + 1 = -(p : ZMod q) := by
      rw [hspq]
      ring
    rw [heq]
    exact hfirst

/-- Conditional strengthening of A10.16 from a half-index to a full-index
lower-square distance. The exceptional offsets zero and one are excluded by
the hypothesis `hs`, rather than addressed by this theorem. -/
theorem lower_square_full_index_of_witnesses
    (hwitness : ExceptionalPrimeWitnessProperty)
    {n m w s : ℕ} (hn : 32 ≤ n) (hB : Brocard.IsSolution n m)
    (hroot : m = w ^ 2 + s) (hs : 2 ≤ s) : n ≤ s := by
  by_contra! hsmall
  exact no_close_lower_square_of_witnesses hwitness hn hB hroot hs hsmall

end Brocard.LowerGap
