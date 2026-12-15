-- --- Imports --- --

import Brocard.Problem.Statement
import drafts.ConditionalHeight.Height

/-!
Claims P, E8 and E8.1. Fix the statements for the optional export comparison.
Only the definitions are imported. The checks by reflexivity expand the project's
predicates to the natural-number problem. This file provides no proof of H or P.
-/

set_option autoImplicit false

namespace Brocard.HeightReference

open Brocard.Draft.ConditionalHeight

-- --- Reference propositions --- --

----------------------------------------------------------------
/-- The statement conditional on the quadratic height inequality. -/
def conditional : Prop := Height → Brocard.Conjecture

----------------------------------------------------------------
/-- Both variables are arbitrary natural numbers, including zero. -/
def pairs : Prop :=
  ∀ {n m : ℕ}, IsSolution n m ↔
    (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71)

-- --- The explicit arithmetic statements --- --

----------------------------------------------------------------
example : Brocard.Conjecture = ({n : ℕ | ∃ m : ℕ, n.factorial + 1 = m ^ 2} = {4, 5, 7}) :=
  rfl

----------------------------------------------------------------
example : pairs = (∀ {n m : ℕ}, n.factorial + 1 = m ^ 2 ↔
    (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71)) :=
  rfl

end Brocard.HeightReference
