import Mathlib

/-!
Auxiliary arithmetic for the H5 signed-gap continuation.
Standalone, unbuilt draft; no Lean verification of the analytic claims.
-/

namespace Brocard.SharpCapacityUnitGapDraft

theorem omitted_cofactor_identity (A E z u v g : ℤ)
    (hE : E = u * z) (hv : v = A * z) (hg : g = u - v) :
    E = A * z ^ 2 + g * z := by
  rw [hE, hg, hv]
  ring

theorem forced_modulus_divides_defect (A E z g G : ℤ)
    (hE : E = A * z ^ 2 + g * z) (hG : G ∣ A) :
    G ∣ E - g * z := by
  obtain ⟨a, ha⟩ := hG
  refine ⟨a * z ^ 2, ?_⟩
  rw [hE, ha]
  ring

theorem aligned_signed_gap_difference (u v w t g h s : ℤ)
    (hu : u = v + g) (hw : w = t + h) (hs : g = s * h) :
    u - s * w = v - s * t := by
  rw [hu, hw, hs]
  ring

end Brocard.SharpCapacityUnitGapDraft

#print axioms Brocard.SharpCapacityUnitGapDraft.omitted_cofactor_identity
#print axioms Brocard.SharpCapacityUnitGapDraft.forced_modulus_divides_defect
#print axioms Brocard.SharpCapacityUnitGapDraft.aligned_signed_gap_difference
