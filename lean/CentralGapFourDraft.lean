import Mathlib.Tactic.Ring

/-! U2.5 auxiliary algebra only. Standalone uncompiled draft. -/
namespace Brocard.PrimeJets
theorem gap_four_negative_unit_identity {R : Type*} [CommRing R] (x : R) :
    (x+1)*(x+2)*(x+3)*(x+4)+1 = (x^2+5*x+5)^2 := by
  ring

theorem gap_four_derivative_identity {R : Type*} [CommRing R] (x : R) :
    (x+2)*(x+3)*(x+4)+(x+1)*(x+3)*(x+4)+
    (x+1)*(x+2)*(x+4)+(x+1)*(x+2)*(x+3) =
    2*(x^2+5*x+5)*(2*x+5) := by
  ring
end Brocard.PrimeJets
