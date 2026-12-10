import Mathlib.Algebra.Group.Units.Basic
import Mathlib.Tactic.LinearCombination

/-! Claim U1.16. The algebraic part of the two-digit test at odd
reflected indices, over a ring in which two is invertible. -/

namespace Brocard.PrimeJets

/-- For G-1 = Q(F-1), both vanish exactly when the sum vanishes and Q=1.
Use F=a!+1, G=b!+1, Q=b!/a! in the ring of residues modulo p². -/
theorem reflected_double_lift {R : Type*} [CommRing R] (F G Q : R)
    (h2 : IsUnit (2 : R)) (h : G - 1 = Q * (F - 1)) :
    (F = 0 ∧ G = 0) ↔ (F + G = 0 ∧ Q = 1) := by
  constructor
  · rintro ⟨rfl, rfl⟩
    refine ⟨zero_add _, ?_⟩
    linear_combination h
  · rintro ⟨hs, rfl⟩
    have he : G = F := by linear_combination h
    rw [he] at hs ⊢
    have hf : F = 0 := by
      apply h2.mul_left_cancel
      rw [two_mul, hs, mul_zero]
    exact ⟨hf, hf⟩

end Brocard.PrimeJets
