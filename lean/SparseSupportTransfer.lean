import Mathlib

/-!
An auxiliary product-bound transfer for the sparse-support note.
Draft only: Lean 4.24.0 / pinned Mathlib were not available in this session.
This file neither axiomatizes nor formalizes the p-adic logarithm theorem.
-/

namespace Brocard

theorem sparseSupportProductTransfer
    {ι : Type*} (s : Finset ι) (w : ι → ℝ) (a K L : ℝ)
    (hK : 0 < K) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hL : ∀ i ∈ s, w i ≤ L)
    (ha : a ≤ K * ∏ i ∈ s, w i) :
    a / K ≤ L ^ s.card := by
  have hp : (∏ i ∈ s, w i) ≤ ∏ _i ∈ s, L :=
    Finset.prod_le_prod hw hL
  have hp' : (∏ i ∈ s, w i) ≤ L ^ s.card := by
    simpa using hp
  apply (div_le_iff₀ hK).2
  calc
    a ≤ K * ∏ i ∈ s, w i := ha
    _ ≤ K * L ^ s.card := mul_le_mul_of_nonneg_left hp' (le_of_lt hK)
    _ = L ^ s.card * K := mul_comm _ _

end Brocard

#print axioms Brocard.sparseSupportProductTransfer
