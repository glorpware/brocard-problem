import Mathlib

/-!
Claim R3.13: with 4M = −1 exactly two digits lift.
-/

namespace Brocard.RootTransport

/-- With Wilson's relation 4M=-1 modulo a new prime, precisely the two displayed
    residues lift an old root. This version is valid over any integral domain. -/
theorem new_prime_digits {R : Type*} [CommRing R] [IsDomain R] {M x t : R}
    (hW : 4*M= -1) :
    (x+t*M)*(x+t*M+1)=0 ↔ t=4*x ∨ t=4*(x+1) := by
  constructor
  · intro h
    rcases mul_eq_zero.mp h with e|e
    · left
      linear_combination t*hW - 4*e
    · right
      linear_combination t*hW - 4*e
  · rintro (rfl|rfl)
    · apply mul_eq_zero.mpr (Or.inl ?_)
      linear_combination x*hW
    · apply mul_eq_zero.mpr (Or.inr ?_)
      linear_combination (x+1)*hW

end Brocard.RootTransport
