import Mathlib

/-!
Claim P: the Brocard–Ramanujan conjecture. The only natural numbers n for which n! + 1
is a square are 4, 5 and 7. This file states it and proves nothing about it.

The statement is the one in Google DeepMind's Formal Conjectures,
`FormalConjectures/ErdosProblems/398.lean` (`Erdos398.erdos_398`, commit 7db2ea3b).
-/

namespace Brocard

open Nat

/-- (n, m) solves n! + 1 = m². -/
def IsSolution (n m : ℕ) : Prop := n ! + 1 = m ^ 2

/-- The conjecture: n! + 1 is a square exactly when n is 4, 5 or 7. -/
def Conjecture : Prop := {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}

end Brocard
