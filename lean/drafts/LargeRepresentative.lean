import Mathlib

/-!
Claims E3.101 and E3.123. Two independent residue choices at
primes above n/2 allow a prescribed progression whose least
representative is greater than n.

Uncompiled draft. The sets of allowed residues have sizes
(p-1)/2 and (q-1)/2. The simultaneous representatives supplied
by the Chinese remainder theorem and the size equations are
inputs. The least-prime theorem is separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem large_representative {p q n : ℕ} (hn : 32 ≤ n) (hp : n < 2 * p)
    (hq : n < 2 * q) (S T : Finset ℕ)
    (hs : 2 * S.card + 1 = p) (ht : 2 * T.card + 1 = q)
    (f : ℕ × ℕ → ℕ) (hf : ∀ u ∈ S ×ˢ T, f u % p = u.1 ∧ f u % q = u.2) :
    ∃ u ∈ S ×ˢ T, n < f u := by
  have hi : Set.InjOn f ↑(S ×ˢ T) := by
    intro u hu v hv h
    obtain ⟨h₁, h₂⟩ := hf u hu
    rw [h] at h₁ h₂
    exact Prod.ext (h₁.symm.trans (hf v hv).1) (h₂.symm.trans (hf v hv).2)
  by_contra h
  push_neg at h
  have he : (S ×ˢ T).image f ⊆ Iic n := by
    intro a ha
    obtain ⟨u, hu, rfl⟩ := mem_image.mp ha
    exact mem_Iic.mpr (h u hu)
  have hc := card_le_card he
  rw [card_image_of_injOn hi, card_product, Nat.card_Iic] at hc
  have h₁ : n ≤ 5 * S.card := by omega
  have h₂ : n ≤ 5 * T.card := by omega
  linarith only [hn, hc, Nat.mul_le_mul h₁ h₂, Nat.mul_le_mul_right n hn]

end Brocard.Draft.Frey
