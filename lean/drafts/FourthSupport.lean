import Mathlib

/-!
Claims E3.146 and E3.147. On the possible squarefree products
of 2, 17 and 241, the local tests at three and seven leave
exactly two choices in each of the three lifting problems.

Uncompiled draft. The support restrictions, rational Kummer
points and passage from these tests to Selmer classes are
separate. The tests use Mathlib's Legendre symbol.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

local instance : Fact (Nat.Prime 3) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 7) := ⟨by norm_num⟩

def squareAtThreeSeven (x : ℤ) : Prop :=
  legendreSym 3 x = 1 ∧ legendreSym 7 x = 1

theorem fourth_support {k : ℤ}
    (hk : k = 1 ∨ k = 2 ∨ k = 17 ∨ k = 34 ∨ k = 241 ∨ k = 482 ∨ k = 4097 ∨ k = 8194) :
    (squareAtThreeSeven k ↔ k = 1 ∨ k = 8194) ∧
    (squareAtThreeSeven (5*k) ↔ k = 17 ∨ k = 482) ∧
    (squareAtThreeSeven (13*k) ↔ k = 34 ∨ k = 241) := by
  rcases hk with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num [squareAtThreeSeven]

end Brocard.Draft.Frey
