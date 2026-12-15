import drafts.SuccessorLcm

/-!
Claim W1.14, nine-term partition. On any interval of length H + 1 ≥ 10,
the product of the factorial successors divides their least common
multiple raised to twice the ceiling of (H + 1) / 9.

Uncompiled draft. Every prime other than 23 occurs at most twice per
nine indices, and 23 occurs at most three times in total.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

open Finset Brocard.FactorialSuccessor

private theorem count_blocks {p : ℕ} (hp : p.Prime) (hne : p ≠ 23) (n r : ℕ) :
    ((Ico n (n + 9 * r)).filter fun i => p ∣ successor i).card ≤ 2 * r := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [show n + 9 * (r + 1) = n + 9 * r + 9 by omega,
      ← Ico_union_Ico_eq_Ico (show n ≤ n + 9 * r by omega)
        (show n + 9 * r ≤ n + 9 * r + 9 by omega), filter_union]
    apply (card_union_le _ _).trans
    have hh := nine_hits (a := n + 9 * r) (Or.inr hne) hp
    omega

private theorem count_twenty_three (s : Finset ℕ) :
    (s.filter fun i => 23 ∣ successor i).card ≤ 3 := by
  have hs : (s.filter fun i => 23 ∣ successor i) ⊆
      ((range 23).filter fun i => 23 ∣ successor i) := by
    intro i hi
    have hd := (mem_filter.mp hi).2
    exact mem_filter.mpr ⟨mem_range.mpr (index_lt_divisor (by decide : 1 < 23) hd), hd⟩
  apply (card_le_card hs).trans
  decide +kernel

/-- Natural division computes the ceiling as (H + 9) / 9. -/
theorem nine_blocks_product (n H : ℕ) (hH : 9 ≤ H) :
    (Icc n (n + H)).prod successor ∣
      (Icc n (n + H)).lcm successor ^ (2 * ((H + 9) / 9)) := by
  apply prod_dvd_lcm_pow
  · exact fun _ _ => Nat.succ_ne_zero _
  intro p hp
  by_cases he : p = 23
  · subst p
    exact (count_twenty_three _).trans (by omega)
  have hs : Icc n (n + H) ⊆ Ico n (n + 9 * ((H + 9) / 9)) := by
    intro i hi
    rw [mem_Icc] at hi
    rw [mem_Ico]
    omega
  exact (card_le_card (filter_subset_filter (fun i => p ∣ successor i) hs)).trans
    (count_blocks hp he n _)

end Brocard.Draft.ShortBlocks
