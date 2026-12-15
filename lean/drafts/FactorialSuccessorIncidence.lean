import drafts.FactorialSuccessorWindows
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Order.Interval.Finset.Nat

/-!
Claim W1.8. A fixed $d>1$ divides at most $2\lceil L/7\rceil$ successors in an
interval of $L$ consecutive nonnegative indices. In one seven-term window the gcds
with one fixed successor and distinct other terms are pairwise coprime and their
product divides that fixed successor.

# Incidence and product bounds for factorial successors

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the user explicitly requested additional Lean sources without compilation.

The seven-term common-divisor theorem implies that a fixed divisor greater
than one occurs at most twice in any seven consecutive factorial successors.
Covering an interval by seven-term blocks gives an explicit global count.
For one fixed successor, the gcd overlaps with the other successors in the
same window are pairwise coprime, so their full product divides that successor.

All statements are unconditional. This module depends on the uncompiled
FactorialSuccessorWindows draft and remains outside generated library imports.
-/

set_option autoImplicit false

namespace Brocard.FactorialSuccessorIncidenceDraft

open Brocard.FactorialSuccessorWindowsDraft

/-- The seven-term theorem without an ordering requirement on the three indices. -/
theorem common_divisor_eq_one_of_window {A i j k d : ℕ}
    (hi : A ≤ i ∧ i ≤ A + 6) (hj : A ≤ j ∧ j ≤ A + 6)
    (hk : A ≤ k ∧ k ≤ A + 6)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
    (hdi : d ∣ i.factorial + 1) (hdj : d ∣ j.factorial + 1)
    (hdk : d ∣ k.factorial + 1) : d = 1 := by
  by_cases hij' : i < j
  · by_cases hjk' : j < k
    · exact seven_term_overlap hij' hjk' (by omega) hdi hdj hdk
    · by_cases hik' : i < k
      · exact seven_term_overlap hik' (by omega : k < j) (by omega) hdi hdk hdj
      · exact seven_term_overlap (by omega : k < i) hij' (by omega) hdk hdi hdj
  · by_cases hik' : i < k
    · exact seven_term_overlap (by omega : j < i) hik' (by omega) hdj hdi hdk
    · by_cases hjk' : j < k
      · exact seven_term_overlap hjk' (by omega : k < i) (by omega) hdj hdk hdi
      · exact seven_term_overlap (by omega : k < j) (by omega : j < i)
          (by omega) hdk hdj hdi

/-- Any finite family of hits in a seven-term window has at most two elements. -/
theorem window_hits_card_le_two {A d : ℕ} {s : Finset ℕ} (hd : 1 < d)
    (hwindow : ∀ n ∈ s, A ≤ n ∧ n ≤ A + 6)
    (hhits : ∀ n ∈ s, d ∣ n.factorial + 1) : s.card ≤ 2 := by
  by_contra! hcard
  obtain ⟨i, hi, j, hj, k, hk, hij, hik, hjk⟩ := Finset.two_lt_card.mp hcard
  have heq := common_divisor_eq_one_of_window
    (hwindow i hi) (hwindow j hj) (hwindow k hk) hij hik hjk
    (hhits i hi) (hhits j hj) (hhits k hk)
  omega

/-- The indices in a half-open interval at which a fixed divisor occurs. -/
def successorHits (d a len : ℕ) : Finset ℕ :=
  (Finset.Ico a (a + len)).filter fun n => d ∣ n.factorial + 1

@[simp]
theorem mem_successorHits {d a len n : ℕ} :
    n ∈ successorHits d a len ↔
      (a ≤ n ∧ n < a + len) ∧ d ∣ n.factorial + 1 := by
  simp [successorHits]

private theorem successorHits_mono_length {d a len len' : ℕ} (hlen : len ≤ len') :
    successorHits d a len ⊆ successorHits d a len' := by
  intro n hn
  obtain ⟨⟨hlo, hhi⟩, hdiv⟩ := mem_successorHits.mp hn
  exact mem_successorHits.mpr ⟨⟨hlo, by omega⟩, hdiv⟩

/-- A fixed nontrivial divisor has at most two hits in seven consecutive indices. -/
theorem seven_successor_hits_card_le_two {d : ℕ} (hd : 1 < d) (a : ℕ) :
    (successorHits d a 7).card ≤ 2 := by
  apply window_hits_card_le_two (A := a) hd
  · intro n hn
    have hb := (mem_successorHits.mp hn).1
    omega
  · intro n hn
    exact (mem_successorHits.mp hn).2

/-- An interval made of q seven-term blocks contains at most 2q hits. -/
theorem successor_hits_blocks_bound {d : ℕ} (hd : 1 < d) (a q : ℕ) :
    (successorHits d a (7 * q)).card ≤ 2 * q := by
  induction q with
  | zero => simp [successorHits]
  | succ q ih =>
    have hsplit : successorHits d a (7 * (q + 1)) =
        successorHits d a (7 * q) ∪ successorHits d (a + 7 * q) 7 := by
      ext n
      simp only [Finset.mem_union, mem_successorHits]
      constructor
      · rintro ⟨⟨hlo, hhi⟩, hdiv⟩
        by_cases hcut : n < a + 7 * q
        · exact Or.inl ⟨⟨hlo, hcut⟩, hdiv⟩
        · exact Or.inr ⟨⟨by omega, by omega⟩, hdiv⟩
      · rintro (⟨⟨hlo, hhi⟩, hdiv⟩ | ⟨⟨hlo, hhi⟩, hdiv⟩)
        · exact ⟨⟨hlo, by omega⟩, hdiv⟩
        · exact ⟨⟨by omega, by omega⟩, hdiv⟩
    calc
      (successorHits d a (7 * (q + 1))).card =
          (successorHits d a (7 * q) ∪ successorHits d (a + 7 * q) 7).card := by
        rw [hsplit]
      _ ≤ (successorHits d a (7 * q)).card +
          (successorHits d (a + 7 * q) 7).card := Finset.card_union_le _ _
      _ ≤ 2 * q + 2 :=
        Nat.add_le_add ih (seven_successor_hits_card_le_two hd (a + 7 * q))
      _ = 2 * (q + 1) := by omega

/-- Every interval has at most twice its ceiling number of seven-term blocks. -/
theorem successor_hits_interval_bound {d : ℕ} (hd : 1 < d) (a len : ℕ) :
    (successorHits d a len).card ≤ 2 * ((len + 6) / 7) := by
  have hlen : len ≤ 7 * ((len + 6) / 7) := by omega
  exact (Finset.card_le_card (successorHits_mono_length (d := d) (a := a) hlen)).trans
    (successor_hits_blocks_bound hd a ((len + 6) / 7))

/-- Gcd overlaps with one fixed successor in a seven-term window are pairwise coprime.
The fixed index need not be the first index of the window. -/
theorem overlaps_pairwise_coprime {A i : ℕ} {s : Finset ℕ}
    (hi : A ≤ i ∧ i ≤ A + 6)
    (hs : ∀ j ∈ s, A ≤ j ∧ j ≤ A + 6) (hinot : i ∉ s) :
    (s : Set ℕ).Pairwise fun j k =>
      ((i.factorial + 1).gcd (j.factorial + 1)).Coprime
        ((i.factorial + 1).gcd (k.factorial + 1)) := by
  intro j hj k hk hjk
  change (((i.factorial + 1).gcd (j.factorial + 1)).gcd
    ((i.factorial + 1).gcd (k.factorial + 1))) = 1
  have hleft := Nat.gcd_dvd_left ((i.factorial + 1).gcd (j.factorial + 1))
    ((i.factorial + 1).gcd (k.factorial + 1))
  have hright := Nat.gcd_dvd_right ((i.factorial + 1).gcd (j.factorial + 1))
    ((i.factorial + 1).gcd (k.factorial + 1))
  have hij : i ≠ j := by
    intro heq
    subst j
    exact hinot hj
  have hik : i ≠ k := by
    intro heq
    subst k
    exact hinot hk
  exact common_divisor_eq_one_of_window hi (hs j hj) (hs k hk) hij hik hjk
    (hleft.trans (Nat.gcd_dvd_left ..)) (hleft.trans (Nat.gcd_dvd_right ..))
    (hright.trans (Nat.gcd_dvd_right ..))

private theorem coprime_family_prod_dvd (s : Finset ℕ) (f : ℕ → ℕ) (N : ℕ) :
    (s : Set ℕ).Pairwise (fun j k => (f j).Coprime (f k)) →
      (∀ j ∈ s, f j ∣ N) → (∏ j ∈ s, f j) ∣ N := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    intro hp hd
    rw [Finset.prod_insert ha]
    have hp_s : (s : Set ℕ).Pairwise (fun j k => (f j).Coprime (f k)) := by
      intro j hj k hk hjk
      exact hp (Finset.mem_insert_of_mem hj) (Finset.mem_insert_of_mem hk) hjk
    have hcop : (f a).Coprime (∏ j ∈ s, f j) := by
      apply Nat.Coprime.prod_right
      intro j hj
      apply hp (Finset.mem_insert_self a s) (Finset.mem_insert_of_mem hj)
      intro heq
      subst j
      exact ha hj
    exact hcop.mul_dvd_of_dvd_of_dvd (hd a (Finset.mem_insert_self a s))
      (ih hp_s (fun j hj => hd j (Finset.mem_insert_of_mem hj)))

/-- All gcd overlaps in the window jointly divide the fixed factorial successor. -/
theorem overlap_product_dvd {A i : ℕ} {s : Finset ℕ}
    (hi : A ≤ i ∧ i ≤ A + 6)
    (hs : ∀ j ∈ s, A ≤ j ∧ j ≤ A + 6) (hinot : i ∉ s) :
    (∏ j ∈ s, (i.factorial + 1).gcd (j.factorial + 1)) ∣ i.factorial + 1 := by
  apply coprime_family_prod_dvd
  · exact overlaps_pairwise_coprime hi hs hinot
  · intro j hj
    exact Nat.gcd_dvd_left _ _

/-- The product of overlaps is bounded by the fixed successor itself. -/
theorem overlap_product_le {A i : ℕ} {s : Finset ℕ}
    (hi : A ≤ i ∧ i ≤ A + 6)
    (hs : ∀ j ∈ s, A ≤ j ∧ j ≤ A + 6) (hinot : i ∉ s) :
    (∏ j ∈ s, (i.factorial + 1).gcd (j.factorial + 1)) ≤ i.factorial + 1 := by
  exact Nat.le_of_dvd (Nat.succ_pos i.factorial) (overlap_product_dvd hi hs hinot)

/-- Any uniform lower bound on the overlap factors gives a power budget. -/
theorem overlap_power_bound {A i b : ℕ} {s : Finset ℕ}
    (hi : A ≤ i ∧ i ≤ A + 6)
    (hs : ∀ j ∈ s, A ≤ j ∧ j ≤ A + 6) (hinot : i ∉ s)
    (hlower : ∀ j ∈ s, b ≤ (i.factorial + 1).gcd (j.factorial + 1)) :
    b ^ s.card ≤ i.factorial + 1 := by
  calc
    b ^ s.card = ∏ j ∈ s, b := by simp
    _ ≤ ∏ j ∈ s, (i.factorial + 1).gcd (j.factorial + 1) :=
      Finset.prod_le_prod' hlower
    _ ≤ i.factorial + 1 := overlap_product_le hi hs hinot

end Brocard.FactorialSuccessorIncidenceDraft
