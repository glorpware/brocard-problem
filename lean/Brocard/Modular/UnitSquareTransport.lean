import Mathlib.Algebra.GroupWithZero.Units.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Algebra.Group.Even
import Mathlib.Tactic.Ring

/-! Claim U1.2. Multiplication by a unit square transports squarehood
in any commutative ring, including every prime-power residue ring. -/

namespace Brocard.PrimeJets

/-- If D=F*T and T is a unit, then F is square exactly when T*D is square. -/
theorem unit_square_transport {R : Type*} [CommRing R] (F D : R) (T : Rˣ)
    (h : D = F * (T : R)) : IsSquare F ↔ IsSquare ((T : R) * D) := by
  subst D
  constructor
  · rintro ⟨x, hx⟩
    refine ⟨(T : R) * x, ?_⟩
    rw [hx]
    ring
  · rintro ⟨x, hx⟩
    refine ⟨((T⁻¹ : Rˣ) : R) * x, ?_⟩
    have hi : ((T⁻¹ : Rˣ) : R) * (T : R) = 1 := by simp
    calc
      F = (((T⁻¹ : Rˣ) : R) * (T : R)) ^ 2 * F := by rw [hi]; ring
      _ = ((T⁻¹ : Rˣ) : R) ^ 2 * ((T : R) * (F * (T : R))) := by ring
      _ = ((T⁻¹ : Rˣ) : R) ^ 2 * (x * x) := by rw [hx]
      _ = (((T⁻¹ : Rˣ) : R) * x) * (((T⁻¹ : Rˣ) : R) * x) := by ring

end Brocard.PrimeJets
