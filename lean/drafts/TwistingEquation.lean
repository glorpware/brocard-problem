import Mathlib

/-!
Claim E3.98. A product of units is a square at the odd twisting
prime exactly when the binary sum of its nonsquare indicators
vanishes.

Uncompiled draft. The theorem treats the Legendre-symbol equation.
The remaining local conditions in the descent are external.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

private def binarySign (z : ZMod 2) : ℤ := if z = 0 then 1 else -1

private lemma binarySign_add (x y : ZMod 2) :
    binarySign (x + y) = binarySign x * binarySign y := by
  have h : ∀ z : ZMod 2, z = 0 ∨ z = 1 := by decide
  rcases h x with rfl | rfl <;> rcases h y with rfl | rfl <;>
    norm_num [binarySign, show (1 : ZMod 2) + 1 = 0 by decide]

variable {ℓ : ℕ} [Fact ℓ.Prime]

private lemma symbol_product (S : Finset ℕ)
    (hu : ∀ p ∈ S, ((p : ℤ) : ZMod ℓ) ≠ 0) :
    legendreSym ℓ (∏ p ∈ S, (p : ℤ)) =
      binarySign (∑ p ∈ S, if legendreSym ℓ p = 1 then 0 else 1) := by
  induction S using Finset.induction_on with
  | empty => simp [binarySign]
  | @insert p S hn ih =>
    have hp := hu p (mem_insert_self _ _)
    have ht := ih fun q hq => hu q (mem_insert_of_mem hq)
    rw [prod_insert hn, sum_insert hn, legendreSym.mul, ht, binarySign_add]
    rcases legendreSym.eq_one_or_neg_one ℓ hp with h | h <;> norm_num [h, binarySign]

theorem twisting_equation (S : Finset ℕ)
    (hu : ∀ p ∈ S, ((p : ℤ) : ZMod ℓ) ≠ 0) :
    legendreSym ℓ (∏ p ∈ S, (p : ℤ)) = 1 ↔
      (∑ p ∈ S, if legendreSym ℓ p = 1 then (0 : ZMod 2) else 1) = 0 := by
  rw [symbol_product S hu]
  unfold binarySign
  split <;> simp_all

end Brocard.Draft.Frey
