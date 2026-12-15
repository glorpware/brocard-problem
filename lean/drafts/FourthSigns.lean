import Mathlib

/-!
Claim E3.148. Among the odd primes of 2UV at B = 4096,
the local signs at three, seven and thirteen are negative.
The symbol with dyadic units 7 and 5 and valuations 0 and 1
has positive sign.

Uncompiled draft. The formulas for the Hilbert symbol in terms
of valuations and unit residues are inputs. The exponents in
the odd formula use the valuations of the lines and the three
target coordinates. All of them here are zero or one.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

local instance : Fact (Nat.Prime 3) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 5) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 7) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 13) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 241) := ⟨by norm_num⟩

/-- For two units a,b after removing p^i and p^j respectively. -/
noncomputable def oddLocalSign (p : ℕ) [Fact p.Prime] (i j : ℕ) (a b : ℤ) : ℤ :=
  legendreSym p ((-1)^(i*j) * a^j * b^i)

theorem fourth_odd_signs :
    oddLocalSign 3 0 1 2 91 * oddLocalSign 3 0 1 1 238 *
      oddLocalSign 3 0 0 1 442 = -1 ∧
    oddLocalSign 5 0 0 1 273 * oddLocalSign 5 0 0 1 714 *
      oddLocalSign 5 0 0 4 442 = 1 ∧
    oddLocalSign 7 0 1 4 39 * oddLocalSign 7 0 1 6 102 *
      oddLocalSign 7 0 0 4 442 = -1 ∧
    oddLocalSign 13 0 1 9 21 * oddLocalSign 13 0 0 5 714 *
      oddLocalSign 13 0 1 8 34 = -1 ∧
    oddLocalSign 17 0 0 7 273 * oddLocalSign 17 0 1 4 42 *
      oddLocalSign 17 1 1 16 26 = 1 ∧
    legendreSym 241 273 = 1 ∧ legendreSym 241 714 = 1 ∧ legendreSym 241 442 = 1 := by
  norm_num [oddLocalSign]

theorem fourth_even_sign :
    (273 : ℤ) % 8 = 1 ∧ ((6:ℤ)/2 * (10/2)) % 8 = 7 ∧
    ((714:ℤ)/2) % 8 = 5 ∧
    (-1 : ℤ)^(((7:ℕ)-1)/2 * ((5-1)/2) + (7^2-1)/8) = 1 := by
  decide

end Brocard.Draft.Frey
