import Mathlib

/-! Auxiliary draft for Claim T6.16, not compiled or axiom-audited.
This elementary identity does not formalize Stewart's lemma. -/

namespace Brocard

theorem rankPaddingCancellation {G : Type*} [CommGroup G]
    (q t : G) (b : ℤ) :
    (q / t) ^ b * t ^ b = q ^ b := by
  calc
    (q / t) ^ b * t ^ b = ((q / t) * t) ^ b :=
      (mul_zpow _ _ _).symm
    _ = q ^ b := by simp

end Brocard
