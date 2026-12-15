import Mathlib

/-!
Claim E3.131. If every partial independent row set can be
enlarged in at least m ways, then the number of sets of
size k multiplied by k factorial is at least m to the k.

Uncompiled draft. The extension count is an input from
the rank estimate on every large rectangle of primes.
Rows are distinguished by index even if their vectors agree.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem many_row_sets {ι : Type*} [DecidableEq ι]
    (F : ℕ → Finset (Finset ι)) (m k : ℕ) (h₀ : 1 ≤ (F 0).card)
    (size : ∀ i, ∀ s ∈ F i, s.card = i)
    (grow : ∀ i < k, ∀ s ∈ F i,
      m ≤ ((F (i+1)).filter fun t => s ∈ t.image (fun x => t.erase x)).card) :
    m^k ≤ (F k).card * k.factorial := by
  induction k with
  | zero => simpa using h₀
  | succ k ih =>
    have ht := ih (fun i hi => grow i (by omega))
    have hstep : (F k).card * m ≤ (F (k+1)).card * (k+1) := by
      refine Finset.card_mul_le_card_mul
        (fun s t : Finset ι => s ∈ t.image (fun x => t.erase x)) (grow k (by omega)) ?_
      intro t ht'
      have hs : (F k).filter (fun s => s ∈ t.image (fun x => t.erase x)) ⊆
          t.image (fun x => t.erase x) := fun _ h => (mem_filter.mp h).2
      exact (card_le_card hs).trans (card_image_le.trans (size _ _ ht').le)
    calc
      m^(k+1) = m^k * m := pow_succ m k
      _ ≤ (F k).card * k.factorial * m := Nat.mul_le_mul_right m ht
      _ = (F k).card * m * k.factorial := by ring
      _ ≤ (F (k+1)).card * (k+1) * k.factorial := Nat.mul_le_mul_right _ hstep
      _ = (F (k+1)).card * (k+1).factorial := by rw [Nat.factorial_succ, mul_assoc]

end Brocard.Draft.Frey
