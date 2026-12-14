import Mathlib

/-!
Standalone uncompiled supporting draft for WG1, 2026-12-13.
The pinned Lean 4.24.0 / Mathlib environment is unavailable here.
These statements concern abstract tails, not factorial valuations or
the asymptotic analytic theorems. No new axioms or placeholders.
-/

namespace Brocard.WilsonGapRankDraft

variable {R : Type*} [AddGroup R]

/-- A nonzero coefficient is incident to a nonzero tail. -/
theorem nonzero_adjacent_tail (a b : R) (h : a - b ≠ 0) :
    a ≠ 0 ∨ b ≠ 0 := by
  by_contra hn
  push_neg at hn
  exact h (by rw [hn.1, hn.2, sub_self])

/-- If an incidence outside the bad set forces its tail to vanish,
a nonzero difference must touch that set. Valid over ZMod h as well. -/
theorem difference_incident_to_bad (bad : ℕ → Prop) (tail : ℕ → R)
    (hzero : ∀ i, ¬ bad i → tail i = 0) (i : ℕ)
    (hne : tail i - tail (i + 1) ≠ 0) :
    bad i ∨ bad (i + 1) := by
  classical
  by_contra hn
  push_neg at hn
  exact hne (by rw [hzero i hn.1, hzero (i + 1) hn.2, sub_self])

/-- A finite set contained in the union of two images of a set has
cardinality at most twice the latter's cardinality. -/
theorem two_image_card_bound {α β : Type*} [DecidableEq β]
    (gaps : Finset α) (support : Finset β) (left right : α → β)
    (hs : support ⊆ gaps.image left ∪ gaps.image right) :
    support.card ≤ 2 * gaps.card := by
  calc
    support.card ≤ (gaps.image left ∪ gaps.image right).card :=
      Finset.card_le_card hs
    _ ≤ (gaps.image left).card + (gaps.image right).card :=
      Finset.card_union_le _ _
    _ ≤ gaps.card + gaps.card :=
      Nat.add_le_add Finset.card_image_le Finset.card_image_le
    _ = 2 * gaps.card := by omega

#print axioms nonzero_adjacent_tail
#print axioms difference_incident_to_bad
#print axioms two_image_card_bound

end Brocard.WilsonGapRankDraft
