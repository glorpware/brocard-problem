import Mathlib

/-!
Algebraic auxiliaries for variable-gap primitive-factor packing.
Unbuilt standalone draft; no formalized claim or successful axiom audit.
-/

namespace Brocard.SharpCapacityGapPackingDraft

theorem gap_determinant (u v s t : ℤ) :
    u * t - s * v = u * (t - s) - s * (v - u) := by
  ring

theorem same_left_block_dvd (q u v s t : ℤ)
    (hu : q ∣ u) (hs : q ∣ s) :
    q ∣ u * t - s * v := by
  obtain ⟨a, ha⟩ := hu
  obtain ⟨b, hb⟩ := hs
  refine ⟨a * t - b * v, ?_⟩
  rw [ha, hb]
  ring

theorem same_right_block_dvd (q u v s t : ℤ)
    (hv : q ∣ v) (ht : q ∣ t) :
    q ∣ u * t - s * v := by
  obtain ⟨a, ha⟩ := hv
  obtain ⟨b, hb⟩ := ht
  refine ⟨u * b - s * a, ?_⟩
  rw [ha, hb]
  ring

theorem zero_determinant_dvd_of_bezout (u v s t a b : ℤ)
    (hbez : a * u + b * v = 1) (hdet : u * t = s * v) :
    u ∣ s := by
  refine ⟨a * s + b * t, ?_⟩
  calc
    s = s * (a * u + b * v) := by rw [hbez, mul_one]
    _ = a * s * u + b * (s * v) := by ring
    _ = a * s * u + b * (u * t) := by rw [hdet]
    _ = u * (a * s + b * t) := by ring

end Brocard.SharpCapacityGapPackingDraft

#print axioms Brocard.SharpCapacityGapPackingDraft.gap_determinant
#print axioms Brocard.SharpCapacityGapPackingDraft.same_left_block_dvd
#print axioms Brocard.SharpCapacityGapPackingDraft.same_right_block_dvd
#print axioms Brocard.SharpCapacityGapPackingDraft.zero_determinant_dvd_of_bezout
