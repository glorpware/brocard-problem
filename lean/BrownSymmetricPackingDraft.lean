import Mathlib

/-!
Unregistered auxiliary draft for the final symmetric gap-packing note
(2026-12-11). No pinned Lean build or axiom audit was possible on this
host. These scalar identities do not formalize the sliding integrals,
factorial encoding, analytic prime estimate or either counting theorem.
-/

namespace Brocard.SymmetricPackingDraft

/-- Two signs on an interval of length 2c disagree on length gap. -/
theorem signed_kernel_scalar (c gap : ℝ) :
    (1 / 2 : ℝ) * ((2 * c - gap) - gap) = c - gap := by
  ring

/-- The weighted norm of the restricted centroid minus the full
centroid, after summing eligible and ineligible multiplicity masses. -/
theorem stable_projection_norm {d dk : ℝ}
    (hd : d ≠ 0) (hk : dk ≠ 0) :
    dk * (1 / dk - 1 / d) ^ 2 + (d - dk) * (1 / d) ^ 2 =
      1 / dk - 1 / d := by
  field_simp [hd, hk] <;> ring

/-- The restricted centroid difference has zero weighted total. -/
theorem stable_projection_zero_sum {d dk : ℝ}
    (hd : d ≠ 0) (hk : dk ≠ 0) :
    dk * (1 / dk - 1 / d) + (d - dk) * (-1 / d) = 0 := by
  field_simp [hd, hk] <;> ring

/-- The finite sliding lemma after substituting window radius w/b
and the constant diagonal budget M/b. The boundary term is retained. -/
theorem finite_gap_bound_rearrange {M b w H : ℝ}
    (hb : b ≠ 0) (hw : w ≠ 0) :
    (Real.pi ^ 2 / (8 * (w / b) ^ 2)) * (M / b) *
        (H + 2 * (w / b)) =
      Real.pi ^ 2 * M * b * H / (8 * w ^ 2) +
        Real.pi ^ 2 * M / (4 * w) := by
  field_simp [hb, hw] <;> ring

end Brocard.SymmetricPackingDraft
