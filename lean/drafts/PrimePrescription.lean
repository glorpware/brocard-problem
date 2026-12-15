import Mathlib

/-!
Claims E3.103 and E3.125. A uniform error bound on the averages
of products of signs yields an element matching every target
sign when the principal term exceeds 2^s times the error.

Uncompiled draft. Multiply each character by its target sign
before applying the theorem. The s coordinates here include
both characters modulo eight. The conditional analytic estimate
under Dirichlet GRH is an input and is not proved here.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem prescription {α ι : Type*} [DecidableEq ι] (S : Finset α) (I : Finset ι)
    (w : α → ℝ) (f : α → ι → ℝ)
    (hunit : ∀ p ∈ S, ∀ i ∈ I, f p i = 1 ∨ f p i = -1)
    {A E : ℝ} (hbound : ∀ t ∈ I.powerset,
      |(∑ p ∈ S, w p * ∏ i ∈ t, f p i) - (if t = ∅ then A else 0)| ≤ E)
    (hpos : 2 ^ I.card * E < A) :
    ∃ p ∈ S, ∀ i ∈ I, f p i = 1 := by
  classical
  by_contra h
  push_neg at h
  have hz (p) (hp : p ∈ S) : (∏ i ∈ I, (1 + f p i)) = 0 := by
    obtain ⟨i, hi, hn⟩ := h p hp
    exact prod_eq_zero hi (by rw [(hunit p hp i hi).resolve_left hn, add_neg_cancel])
  have hsum : (∑ t ∈ I.powerset, ∑ p ∈ S, w p * ∏ i ∈ t, f p i) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro p hp
    rw [← mul_sum, ← prod_one_add, hz p hp, mul_zero]
  have he : (∑ t ∈ I.powerset, if t = ∅ then A else 0) ≤
      ∑ t ∈ I.powerset, ((∑ p ∈ S, w p * ∏ i ∈ t, f p i) + E) := by
    apply sum_le_sum
    intro t ht
    linarith only [(abs_le.mp (hbound t ht)).1]
  rw [sum_add_distrib, hsum, zero_add, sum_const, nsmul_eq_mul, card_powerset] at he
  have hem : (∅ : Finset ι) ∈ I.powerset := mem_powerset.mpr (empty_subset _)
  rw [sum_ite_eq', if_pos hem, Nat.cast_pow, Nat.cast_ofNat] at he
  exact hpos.not_ge he

end Brocard.Draft.Frey
