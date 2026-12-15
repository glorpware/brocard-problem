import Mathlib

/-!
Claim E3.145. Two tangent points and the four sets of
unit residues on the covering of P at B = 4096 give
canceling signs at the odd primes of 4095.

Uncompiled draft of the conic and residue arithmetic.
The local lifts, identification of the Hilbert symbols and
treatment of other places are in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem third_tangents (X Y Z W : ℤ) :
    (4097:ℤ)*8^2 - 504^2 = 8192 ∧
    (2:ℤ)*53^2 - 39^2 = 4097 ∧
    4097*8*Z - 504*Y - 8192*W = 8*(4097*Z - 63*Y - 1024*W) ∧
    2*53*Z - 39*X - 4097*W = 106*Z - 39*X - 4097*W := by
  refine ⟨by norm_num, by norm_num, ?_, ?_⟩ <;> ring

def thirdUnits (p z a b : ℤ) : Prop :=
  (4097*z - 1024) % p = a ∧ (106*z - 4097) % p = b

theorem third_residues :
    thirdUnits 3 1 1 2 ∧ thirdUnits 5 (-1) 4 2 ∧
    thirdUnits 7 (-1) 3 4 ∧ thirdUnits 13 (-1) 1 9 := by
  unfold thirdUnits
  decide

local instance : Fact (Nat.Prime 3) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 7) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 13) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩
local instance : Fact (Nat.Prime 241) := ⟨by norm_num⟩

theorem third_symbols :
    (273 : ℤ) = 3*7*13 ∧ (273 : ℤ) % 8 = 1 ∧
    legendreSym 17 273 = 1 ∧ legendreSym 241 273 = 1 ∧
    legendreSym 3 (1*2) * legendreSym 7 (3*4) * legendreSym 13 (1*9) = 1 := by
  norm_num

end Brocard.Draft.Frey
