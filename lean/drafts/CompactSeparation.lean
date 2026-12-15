import Mathlib

/-!
Claim C10.56. A closed convex cone and a disjoint nonempty compact
convex box admit a separator in the dual cone with strictly negative
upper bound on the box.

Uncompiled draft. Proves the nearest point argument in any real Hilbert space.
Trace normalization and the finite matrix objective are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Set
open scoped Pointwise

/-- Project zero onto cone minus box. The cone only needs to contain zero
and be closed under doubling for this separation step. -/
theorem separate_compact_box {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [CompleteSpace E] {C D : Set E}
    (hC : Convex ℝ C) (hD : Convex ℝ D) (hcl : IsClosed C) (hco : IsCompact D)
    (h0 : (0 : E) ∈ C) (h2 : ∀ p ∈ C, p + p ∈ C)
    (hne : D.Nonempty) (hd : Disjoint C D) :
    ∃ y : E, y ≠ 0 ∧ (∀ p ∈ C, 0 ≤ inner ℝ y p) ∧
      (∀ d ∈ D, inner ℝ y d ≤ -‖y‖ ^ 2) := by
  have hc : IsClosed (C - D) := by
    rw [sub_eq_add_neg]
    exact hcl.add_right_of_isCompact hco.neg
  have hn : (C - D).Nonempty := by
    obtain ⟨d, hd'⟩ := hne
    exact ⟨0 - d, 0, h0, d, hd', rfl⟩
  obtain ⟨y, hy, hymin⟩ :=
    exists_norm_eq_iInf_of_complete_convex hn hc.isComplete (hC.sub hD) 0
  have hmin := (norm_eq_iInf_iff_real_inner_le_zero (hC.sub hD) hy).mp hymin
  have hbound (p : E) (hp : p ∈ C) (d : E) (hd' : d ∈ D) :
      ‖y‖ ^ 2 ≤ inner ℝ y p - inner ℝ y d := by
    have h := hmin (p - d) ⟨p, hp, d, hd', rfl⟩
    rw [zero_sub, inner_neg_left, inner_sub_right, inner_sub_right,
      real_inner_self_eq_norm_sq] at h
    linarith only [h]
  obtain ⟨p, hp, d, hd', hpd⟩ := hy
  have he : inner ℝ y p - inner ℝ y d = ‖y‖ ^ 2 := by
    rw [← inner_sub_right, hpd, real_inner_self_eq_norm_sq]
  refine ⟨y, ?_, ?_, ?_⟩
  · intro hz
    have heq := sub_eq_zero.mp (hpd.trans hz)
    rw [heq] at hp
    exact Set.disjoint_left.mp hd hp hd'
  · intro p' hp'
    have ht := hbound (p + p) (h2 p hp) d hd'
    rw [inner_add_right] at ht
    have hz := hbound 0 h0 d hd'
    rw [inner_zero_right] at hz
    linarith only [ht, hz, he, hbound p' hp' d hd']
  · intro d' hd''
    have hz := hbound 0 h0 d' hd''
    rw [inner_zero_right] at hz
    linarith only [hz]

end Brocard.Draft.Kernel
