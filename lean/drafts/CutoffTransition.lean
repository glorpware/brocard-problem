import Mathlib

/-!
Claim E3.151. Strict cutoffs of a finite positive mass give
closed sublevel sets. If two opposite cutoffs always leave one
of the two masses small, some cutoff leaves both small.

Uncompiled draft. The proof uses connectedness of a real interval
in place of the left-continuity argument in the manuscript.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Set

theorem closed_tail_sublevel {ι : Type*} (s : Finset ι) (r w : ι → ℝ)
    (b : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    IsClosed {x : ℝ | (∑ i ∈ s, (Ioi (r i)).indicator (fun _ => w i) x) ≤ b} := by
  have hl := lowerSemicontinuous_sum (a := s)
    (f := fun i => (Ioi (r i)).indicator (fun _ => w i))
    (fun i hi => isOpen_Ioi.lowerSemicontinuous_indicator (hw i hi))
  exact hl.isClosed_preimage b

theorem cutoff_transition (P Q : ℝ → ℝ) {s b : ℝ} (hs : 0 ≤ s)
    (hP : IsClosed {x | P x ≤ b}) (hQ : IsClosed {x | Q x ≤ b})
    (hp : P 0 ≤ b) (hq : Q 0 ≤ b)
    (h : ∀ x ∈ Icc 0 s, P x ≤ b ∨ Q (s - x) ≤ b) :
    ∃ x ∈ Icc 0 s, P x ≤ b ∧ Q (s - x) ≤ b := by
  have hQ' : IsClosed {x : ℝ | Q (s - x) ≤ b} :=
    hQ.preimage (continuous_const.sub continuous_id : Continuous (fun x : ℝ => s - x))
  have hcover : Icc 0 s ⊆ {x | P x ≤ b} ∪ {x | Q (s - x) ≤ b} := fun x hx => h x hx
  exact isPreconnected_Icc_aux 0 s _ _ hs hP hQ' hcover
    ⟨left_mem_Icc.mpr hs, hp⟩
    ⟨right_mem_Icc.mpr hs, show Q (s - s) ≤ b by simpa using hq⟩

end Brocard.Draft.CrossResidue
