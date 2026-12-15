import Mathlib

/-!
Claim B8.141. A row can exclude at most two vertices when excluded
vertices with the same sign differ at most once and those with
opposite signs are antipodal. Thus q such rows leave a vertex in
dimension q whenever 2q < 2^q.

Uncompiled draft. The two distance tests are the hypotheses here.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {ι : Type*}

private theorem same_other {x y z : ι → Bool}
    (h : ∀ i, x i ≠ y i) (h' : ∀ i, x i ≠ z i) : y = z := by
  funext i
  have hi := h i
  have hi' := h' i
  revert hi hi'
  cases x i <;> cases y i <;> cases z i <;> decide

private theorem close_family (s : Finset (ι → Bool))
    (h : ∀ x ∈ s, ∀ y ∈ s, ∀ i j, x i ≠ y i → x j ≠ y j → i = j) :
    s.card ≤ 2 := by
  by_contra! hcard
  obtain ⟨x, y, z, hx, hy, hz, hxy, hxz, hyz⟩ := two_lt_card_iff.mp hcard
  obtain ⟨i, hi⟩ : ∃ i, x i ≠ y i := by
    by_contra! he
    exact hxy (funext he)
  have he : z i = x i ∨ z i = y i := by
    revert hi
    cases x i <;> cases y i <;> cases z i <;> decide
  rcases he with he | he
  · apply hxz
    funext j
    by_cases hij : i = j
    · rw [← hij, he]
    have h₁ : x j = y j := by_contra fun hn => hij (h x hx y hy i j hi hn)
    have h₂ : z j = y j := by_contra fun hn =>
      hij (h z hz y hy i j (by rw [he]; exact hi) hn)
    exact h₁.trans h₂.symm
  · apply hyz
    funext j
    by_cases hij : i = j
    · rw [← hij, he]
    have h₁ : x j = y j := by_contra fun hn => hij (h x hx y hy i j hi hn)
    have h₂ : x j = z j := by_contra fun hn =>
      hij (h x hx z hz i j (by rw [he]; exact hi) hn)
    exact h₁.symm.trans h₂

theorem forbidden_card (s : Finset (ι → Bool)) (c : (ι → Bool) → Bool)
    (near : ∀ x ∈ s, ∀ y ∈ s, c x = c y →
      ∀ i j, x i ≠ y i → x j ≠ y j → i = j)
    (far : ∀ x ∈ s, ∀ y ∈ s, c x ≠ c y → ∀ i, x i ≠ y i) :
    s.card ≤ 2 := by
  classical
  by_cases h : ∃ x ∈ s, ∃ y ∈ s, c x ≠ c y
  · obtain ⟨x, hx, y, hy, hxy⟩ := h
    have hs : s ⊆ {x, y} := by
      intro z hz
      by_cases hxz : c x = c z
      · have hyz : c y ≠ c z := by rw [← hxz]; exact Ne.symm hxy
        exact mem_insert.mpr (Or.inl (same_other (far y hy z hz hyz) (far y hy x hx hxy.symm)))
      · exact mem_insert.mpr (Or.inr (mem_singleton.mpr
          (same_other (far x hx z hz hxz) (far x hx y hy hxy))))
    exact (card_le_card hs).trans card_le_two
  apply close_family
  intro x hx y hy
  exact near x hx y hy (Classical.byContradiction fun hn => h ⟨x, hx, y, hy, hn⟩)

theorem corner_left {q : ℕ} (bad : Fin q → Finset (Fin q → Bool))
    (hb : ∀ i, (bad i).card ≤ 2) (hq : q * 2 < 2 ^ q) :
    ∃ x, ∀ i, x ∉ bad i := by
  classical
  have h : (univ.biUnion bad).card < (univ : Finset (Fin q → Bool)).card := by
    refine lt_of_le_of_lt (card_biUnion_le_card_mul _ _ 2 (fun i _ => hb i)) ?_
    simpa [Fintype.card_pi_const] using hq
  obtain ⟨x, _, hx⟩ := exists_mem_notMem_of_card_lt_card h
  exact ⟨x, fun i hi => hx (mem_biUnion.mpr ⟨i, mem_univ _, hi⟩)⟩

end Brocard.Draft.Cover
