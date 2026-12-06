import Mathlib

/-!
Claim A8.4: a subfamily C that uses nearly all of the weight of E uses nearly all of it
in every subfamily B, up to the total deficit.
-/

namespace Brocard.QuarticDepth

/-- A chosen set C that uses nearly all available mass E must use that same
mass in *every* subfamily B, up to the total deficit. -/
theorem band_mass_lower_bound {ι : Type*} [DecidableEq ι] {B C E : Finset ι}
    (hB : B ⊆ E) (hC : C ⊆ E) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    (∑ i ∈ B, w i) - ((∑ i ∈ E, w i) - ∑ i ∈ C, w i) ≤ ∑ i ∈ B ∩ C, w i := by
  have hsub : B \ (B ∩ C) ⊆ E \ C := by
    intro i hi
    simp only [Finset.mem_sdiff, Finset.mem_inter] at hi ⊢
    exact ⟨hB hi.1, fun hiC => hi.2 ⟨hi.1, hiC⟩⟩
  have hh := Finset.sum_le_sum_of_subset_of_nonneg hsub (f := w) (fun i _ _ => hw i)
  have h₁ := Finset.sum_sdiff (Finset.inter_subset_left (s₁ := B) (s₂ := C)) (f := w)
  have h₂ := Finset.sum_sdiff hC (f := w)
  linarith

end Brocard.QuarticDepth
