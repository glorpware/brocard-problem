import Mathlib.Tactic.Ring

/-! U3.1 elementary Gaussian transport identities. Standalone uncompiled draft. -/
namespace Brocard.PrimeJets

theorem gaussian_lower_plus {R : Type*} [CommRing R] (i z : R)
    (hi : i * i = -1) :
    z + i = i * (1 - i * z) := by
  calc
    z + i = i - (-1 : R) * z := by ring
    _ = i - (i * i) * z := by rw [hi]
    _ = i * (1 - i * z) := by ring

theorem gaussian_lower_minus {R : Type*} [CommRing R] (i z : R)
    (hi : i * i = -1) :
    z - i = -i * (1 + i * z) := by
  calc
    z - i = -i - (-1 : R) * z := by ring
    _ = -i - (i * i) * z := by rw [hi]
    _ = -i * (1 + i * z) := by ring

end Brocard.PrimeJets
