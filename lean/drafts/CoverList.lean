import Mathlib

/-!
Claim B8.135. If each guess hits at most m patterns then q guesses
cover at most q m. In the other direction, when every pattern misses
at most a fraction 1 − p of the guesses and q p exceeds the logarithm
of the number of patterns, some list of length q covers them all.

Uncompiled draft. For the upper bound use prefix assignments and take
the candidate guesses to be all full guesses on that prefix.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset Real

variable {Ω ι : Type*} {q : ℕ}

theorem covered_count (T : Finset Ω) (hit : Fin q → Finset Ω) {m : ℕ}
    (hc : ∀ x ∈ T, ∃ i, x ∈ hit i) (hm : ∀ i, (hit i).card ≤ m) :
    T.card ≤ q * m := by
  classical
  have ht : T ⊆ univ.biUnion hit := by
    intro x hx
    obtain ⟨i, hi⟩ := hc x hx
    exact mem_biUnion.mpr ⟨i, mem_univ _, hi⟩
  refine (card_le_card ht).trans ?_
  simpa using card_biUnion_le_card_mul univ hit m (fun i _ => hm i)

private theorem few_misses (T M G : ℕ) (ht : 0 < T) (hg : 0 < G) {p : ℝ}
    (hm : (M : ℝ) ≤ (1 - p) * G) (hq : log T < (q : ℝ) * p) :
    T * M ^ q < G ^ q := by
  have ht' : 0 < (T : ℝ) := by exact_mod_cast ht
  have hg' : 0 < (G : ℝ) := by exact_mod_cast hg
  have he : (M : ℝ) ≤ exp (-p) * G := by
    refine hm.trans (mul_le_mul_of_nonneg_right ?_ hg'.le)
    rw [sub_eq_neg_add]
    exact add_one_le_exp _
  have h : (T : ℝ) * exp (-p) ^ q < 1 := by
    rw [← exp_nat_mul, ← exp_log ht', ← exp_add, exp_lt_one_iff]
    linarith only [hq]
  have h' : (T : ℝ) * (M : ℝ) ^ q < (G : ℝ) ^ q := by
    calc
      _ ≤ T * (exp (-p) * G) ^ q :=
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) he q) ht'.le
      _ < _ := by
        rw [mul_pow, ← mul_assoc]
        exact mul_lt_of_lt_one_left (pow_pos hg' q) h
  exact_mod_cast h'

theorem cover_exists (T : Finset Ω) (G : Finset ι) (miss : Ω → Finset ι)
    (ht : T.Nonempty) (hg : G.Nonempty) {p : ℝ}
    (hm : ∀ x ∈ T, ((miss x).card : ℝ) ≤ (1 - p) * G.card)
    (hq : log T.card < (q : ℝ) * p) :
    ∃ L : Fin q → ι, (∀ i, L i ∈ G) ∧ ∀ x ∈ T, ∃ i, L i ∉ miss x := by
  classical
  let bad := fun x => Fintype.piFinset fun _ : Fin q => miss x
  let allLists := Fintype.piFinset fun _ : Fin q => G
  obtain ⟨y, hy, hmax⟩ := T.exists_max_image (fun x => (miss x).card) ht
  have hlt : (T.biUnion bad).card < allLists.card := by
    have hbound : ∀ x ∈ T, (bad x).card ≤ (miss y).card ^ q := by
      intro x hx
      dsimp only [bad]
      rw [Fintype.card_piFinset_const]
      exact Nat.pow_le_pow_left (hmax x hx) _
    refine lt_of_le_of_lt (card_biUnion_le_card_mul T bad _ hbound) ?_
    dsimp only [allLists]
    rw [Fintype.card_piFinset_const]
    exact few_misses _ _ _ (card_pos.mpr ht) (card_pos.mpr hg) (hm y hy) hq
  obtain ⟨L, hL, hgood⟩ := exists_mem_notMem_of_card_lt_card hlt
  refine ⟨L, Fintype.mem_piFinset.mp hL, ?_⟩
  intro x hx
  by_contra! hn
  exact hgood (mem_biUnion.mpr ⟨x, hx, Fintype.mem_piFinset.mpr hn⟩)

end Brocard.Draft.Cover
