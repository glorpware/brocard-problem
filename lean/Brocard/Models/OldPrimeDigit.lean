import Mathlib

/-!
Claim R3.12: when x(x+1) = 0 in the ring, exactly one digit lifts.
-/

namespace Brocard.RootTransport

/-- If the growth factor divides M, the unique digit is explicit even in characteristic two.
    Variables are residues modulo the growth factor; x(x+1)=0 is inherited from M|x(x+1). -/
theorem old_digit {R : Type*} [CommRing R] {x j t : R} (h : x*(x+1)=0) :
    j+(2*x+1)*t=0 ↔ t= -j*(2*x+1) := by
  constructor
  · intro e
    linear_combination (2*x+1)*e-4*t*h
  · intro e
    linear_combination (2*x+1)*e-4*j*h

end Brocard.RootTransport
