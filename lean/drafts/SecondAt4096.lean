import Mathlib

/-!
Claim E3.144. All four cross entries at the positive sign
for B = 4096 have Legendre symbol -1. The resulting binary
form has radical spanned by the two within-side sums.

Uncompiled draft. The four coordinates are indexed by
65, 105, 17 and 241. The formula identifying this form
with the second pairing is a written input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

local instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 241) := ⟨by norm_num⟩

theorem four_cross_entries :
    legendreSym 17 65 = -1 ∧ legendreSym 17 105 = -1 ∧
    legendreSym 241 65 = -1 ∧ legendreSym 241 105 = -1 := by
  norm_num

theorem second_radical_4096 (a b c d : ZMod 2) :
    (∀ u v w z : ZMod 2, (a+b)*(w+z) + (c+d)*(u+v) = 0) ↔
      a = b ∧ c = d := by
  have h : ∀ x y : ZMod 2, x+y = 0 ↔ x = y := by decide
  constructor
  · intro hp
    constructor
    · apply (h a b).mp
      simpa using hp 0 0 1 0
    · apply (h c d).mp
      simpa using hp 1 0 0 0
  · rintro ⟨hab, hcd⟩ u v w z
    rw [(h a b).mpr hab, (h c d).mpr hcd, zero_mul, zero_mul, add_zero]

end Brocard.Draft.Frey
