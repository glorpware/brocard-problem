import Mathlib

/-!
Claim E3.133. When each prime set yields at least m parameters,
and every parameter can arise only from subsets of a set
of at most w primes, the number produced times 2^w is at
least m times the number of prime sets.

Uncompiled draft. This is the multiplicity bound. The prime
sets and the supply of admissible parameters for each set
are inputs. The incidence relation includes the choice of
columns fixed in the construction.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem many_parameters {ι β : Type*} [DecidableEq ι]
    (P : Finset (Finset ι)) (B : Finset β) (support : β → Finset ι)
    (E : Finset ι → β → Prop) [∀ s b, Decidable (E s b)] (m w : ℕ)
    (supply : ∀ s ∈ P, m ≤ (B.bipartiteAbove E s).card)
    (size : ∀ b ∈ B, (support b).card ≤ w)
    (cover : ∀ s ∈ P, ∀ b ∈ B, E s b → s ⊆ support b) :
    P.card * m ≤ B.card * 2^w := by
  refine Finset.card_mul_le_card_mul E supply ?_
  intro b hb
  have h : P.bipartiteBelow E b ⊆ (support b).powerset := by
    intro s hs
    obtain ⟨hP, hE⟩ := (mem_bipartiteBelow E).mp hs
    exact mem_powerset.mpr (cover s hP b hb hE)
  apply (card_le_card h).trans
  rw [card_powerset]
  exact Nat.pow_le_pow_right (by decide) (size b hb)

end Brocard.Draft.Frey
