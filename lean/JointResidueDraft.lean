import Mathlib

/-! UNBUILT draft: auxiliary unit-group equalities used in the
CRT target formula. No analytic theorem is formalized here. -/

namespace JointResidueDraft

variable {G : Type*} [CommGroup G]

theorem left_target (V W g : G) :
    V * W = g ↔ W = V⁻¹ * g := by
  constructor
  · intro h
    calc
      W = V⁻¹ * (V * W) := by group
      _ = V⁻¹ * g := by rw [h]
  · intro h
    rw [h]
    group

theorem right_target (C W g : G) :
    C * W⁻¹ = g ↔ W = g⁻¹ * C := by
  constructor
  · intro h
    calc
      W = (C * W⁻¹)⁻¹ * C := by group
      _ = g⁻¹ * C := by rw [h]
  · intro h
    rw [h]
    group

#print axioms left_target
#print axioms right_target

end JointResidueDraft
