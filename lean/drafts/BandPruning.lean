import Mathlib

/-!
Claim I4.38. If each deletion costs at most D terms and halves the
positive subgroup order, the total number discarded is at most
D times the integer base-two logarithm of the initial order.

Uncompiled draft. The existence of a deletion step is the kernel
argument in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Finset

theorem prune_band {ι : Type*} (S : Finset ι) (size : Finset ι → ℕ) (D : ℕ)
    (good : Finset ι → Prop) (hp : ∀ s ⊆ S, 0 < size s)
    (hstep : ∀ s ⊆ S, good s ∨
      ∃ t ⊆ s, 2 * size t ≤ size s ∧ s.card ≤ t.card + D) :
    ∃ t ⊆ S, good t ∧ S.card ≤ t.card + Nat.log 2 (size S) * D := by
  suffices aux : ∀ k : ℕ, ∀ s ⊆ S, size s < 2 ^ (k + 1) →
      ∃ t ⊆ s, good t ∧ s.card ≤ t.card + k * D from
    aux _ _ (Subset.refl S) (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _)
  intro k
  induction k with
  | zero =>
    intro s hs hk
    rcases hstep s hs with h | ⟨u, hu, he, _⟩
    · exact ⟨s, Subset.refl _, h, Nat.le_add_right _ _⟩
    · have h₁ := hp u (hu.trans hs)
      norm_num at hk
      omega
  | succ k ih =>
    intro s hs hk
    rcases hstep s hs with h | ⟨u, hu, he, hd⟩
    · exact ⟨s, Subset.refl _, h, Nat.le_add_right _ _⟩
    · have hk' : size u < 2 ^ (k + 1) := by
        rw [pow_succ] at hk
        omega
      obtain ⟨t, ht, hg, hcard⟩ := ih u (hu.trans hs) hk'
      refine ⟨t, ht.trans hu, hg, ?_⟩
      rw [Nat.succ_mul]
      omega

end Brocard.Draft.Split
