import drafts.CoverPrefix

/-!
Claim B8.135. Reflecting the remainder of a path after its first strict
crossing injects the paths which end inside the threshold into paths
which end outside. Hence a trimmed test covers at most twice as many
sign patterns as the full test.

Uncompiled draft. The finite family below is closed under suffix
reflection. The independent fair sign cube has this symmetry.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {Ω : Type*}

private noncomputable def firstHit (A : Ω → ℕ → ℝ) (u : ℝ) (n : ℕ) (ω : Ω) : ℕ := by
  classical
  exact if h : ∃ k ≤ n, u < |A ω k| then Nat.find h else 0

private theorem first_spec {A : Ω → ℕ → ℝ} {u : ℝ} {n : ℕ} {ω : Ω}
    (h : ∃ k ≤ n, u < |A ω k|) :
    firstHit A u n ω ≤ n ∧ u < |A ω (firstHit A u n ω)| ∧
      ∀ k ≤ n, u < |A ω k| → firstHit A u n ω ≤ k := by
  classical
  simp only [firstHit, dif_pos h]
  exact ⟨(Nat.find_spec h).1, (Nat.find_spec h).2, fun _ hk ha => Nat.find_min' h ⟨hk, ha⟩⟩

theorem reflect_hits {n : ℕ} {u : ℝ} (S : Finset Ω) (A : Ω → ℕ → ℝ)
    (flip : ℕ → Ω → Ω) (hclosed : ∀ k ≤ n, ∀ ω ∈ S, flip k ω ∈ S)
    (hundo : ∀ k ≤ n, Function.Involutive (flip k))
    (hkeep : ∀ k ≤ n, ∀ ω, ∀ i ≤ k, A (flip k ω) i = A ω i)
    (hend : ∀ k ≤ n, ∀ ω, A (flip k ω) n = 2 * A ω k - A ω n)
    (T : Finset Ω) (hsub : T ⊆ S) (hp : ∀ ω ∈ T, ∃ k ≤ n, u < |A ω k|) :
    T.card ≤ 2 * (S.filter fun ω => u < |A ω n|).card := by
  classical
  let B := S.filter fun ω => u < |A ω n|
  let k := firstHit A u n
  let f := fun ω => flip (k ω) ω
  have hs : ∀ ω ∈ T, k ω ≤ n ∧ u < |A ω (k ω)| ∧
      ∀ i ≤ n, u < |A ω i| → k ω ≤ i := fun ω hω => first_spec (hp ω hω)
  have hi : ∀ ω ∈ T, f (f ω) = ω := by
    intro ω hω
    obtain ⟨hk, hu, hm⟩ := hs ω hω
    have hu' : u < |A (f ω) (k ω)| := by
      dsimp only [f]
      rwa [hkeep _ hk _ _ le_rfl]
    obtain ⟨hk', hu'', hm'⟩ := first_spec
      (show ∃ i ≤ n, u < |A (f ω) i| from ⟨_, hk, hu'⟩)
    have hle : k (f ω) ≤ k ω := hm' _ hk hu'
    have heq : k (f ω) = k ω := by
      refine le_antisymm hle (hm _ hk' ?_)
      rw [← hkeep _ hk ω _ hle]
      exact hu''
    change flip (k (f ω)) (flip (k ω) ω) = ω
    rw [heq]
    exact hundo _ hk ω
  have hle : (T \ B).card ≤ B.card := by
    apply card_le_card_of_injOn f
    · intro ω hω
      obtain ⟨hT, hB⟩ := mem_sdiff.mp hω
      have hS := hsub hT
      obtain ⟨hk, hu, _⟩ := hs ω hT
      have hn : |A ω n| ≤ u := le_of_not_gt fun h => hB (mem_filter.mpr ⟨hS, h⟩)
      refine mem_filter.mpr ⟨hclosed _ hk ω hS, ?_⟩
      dsimp only [f]
      rw [hend _ hk]
      rcases lt_abs.mp hu with h | h
      · exact lt_abs.mpr (Or.inl (by linarith only [h, hn, le_abs_self (A ω n)]))
      · exact lt_abs.mpr (Or.inr (by linarith only [h, hn, neg_le_abs (A ω n)]))
    · intro ω hω ω' hω' he
      have hh := congrArg f he
      rwa [hi ω (mem_sdiff.mp hω).1, hi ω' (mem_sdiff.mp hω').1] at hh
  change T.card ≤ 2 * B.card
  have hcount : T.card ≤ (T \ B).card + B.card := card_le_card_sdiff_add_card
  omega

end Brocard.Draft.Cover
