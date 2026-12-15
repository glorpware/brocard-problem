import Mathlib

/-!
Claim E3.148. At the five indicated odd primes the displayed
residues solve both scaled covering equations, with unit
derivatives. They give the specified residues of the three
tangents. At two the two numerators admit the stated
normalization by 256 and both line residues are fixed.

Uncompiled draft. Hensel lifting and local pairing theory
are external to this check.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

/-- The divisors a and b are the factors removed from the first
and second equations. The prime is p, the precision modulus m. -/
def fourthRow (p m a b X Y Z u v w : ℤ) : Prop :=
  (51*Y^2 - 15*X^2 - 3969^2) % (m*a) = 0 ∧
  (85*Z^2 - 15*X^2 - 4225^2) % (m*b) = 0 ∧
  51 % a = 0 ∧ 85 % b = 0 ∧
  (2*(51/a)*Y) % p ≠ 0 ∧ (2*(85/b)*Z) % p ≠ 0 ∧
  (65*Z - 33*Y - 7712) % m = u ∧
  (136*Z - 27*X - 54925) % m = v ∧
  (68*Y - 25*X - 27783) % m = w

theorem fourth_residues :
    fourthRow 3 3 3 1 1 1 2 2 1 1 ∧
    fourthRow 5 5 1 5 1 4 3 1 1 4 ∧
    fourthRow 7 7 1 1 3 6 2 4 6 4 ∧
    fourthRow 13 13 1 1 4 2 8 9 5 8 ∧
    fourthRow 17 289 17 17 27 40 30 143 157 272 := by
  unfold fourthRow
  decide

theorem fourth_dyadic (y z : ℤ) :
    ((15:ℤ)*663^2 + 3969^2) % 2048 = 256*3 ∧
    ((15:ℤ)*663^2 + 4225^2) % 2048 = 256*5 ∧
    (51:ℤ) % 8 = 3 ∧ (85:ℤ) % 8 = 5 ∧
    (136*(16*z) - 27*663 - 54925) % 16 = 6 ∧
    (68*(16*y) - 25*663 - 27783) % 16 = 10 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_, ?_⟩ <;> omega

end Brocard.Draft.Frey
