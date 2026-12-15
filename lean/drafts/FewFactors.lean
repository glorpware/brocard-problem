import Mathlib

/-!
Claim E3.132. If the mean number of prime factors is at
most three times a positive scale, at least half the terms
have at most six times that scale.

Uncompiled draft. Apply this to the distinct-prime counts
with scale equal to the square root of log X. The estimate
for the sum in a progression is an input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem half_few_factors {ι : Type*} (s : Finset ι) (w : ι → ℕ)
    {a : ℝ} (ha : 0 < a)
    (hw : ∑ i ∈ s, (w i : ℝ) ≤ s.card * (3 * a)) :
    s.card ≤ 2 * (s.filter fun i => (w i : ℝ) ≤ 6*a).card := by
  let p (i : ι) := (w i : ℝ) ≤ 6*a
  let t := s.filter fun i => ¬p i
  have h : (t.card : ℝ) * (6*a) ≤ s.card * (3*a) := calc
    _ = ∑ _i ∈ t, 6*a := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ t, (w i : ℝ) :=
      sum_le_sum fun i hi => (lt_of_not_ge (mem_filter.mp hi).2).le
    _ ≤ ∑ i ∈ s, (w i : ℝ) :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => by positivity
    _ ≤ _ := hw
  have hs : (2 : ℝ) * t.card ≤ s.card := by
    apply le_of_mul_le_mul_right _ ha
    linarith only [h]
  have ht : 2 * t.card ≤ s.card := by exact_mod_cast hs
  have he : (s.filter p).card + t.card = s.card :=
    filter_card_add_filter_neg_card_eq_card p
  change s.card ≤ 2 * (s.filter p).card
  omega

end Brocard.Draft.Frey
