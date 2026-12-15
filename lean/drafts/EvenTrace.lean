import Mathlib

/-!
Claim E3.141. At an odd good prime p, an even trace in
the open interval from -p to p is determined by its residue
modulo p.

Uncompiled draft of the uniqueness argument for the second
method. It does not execute the coefficient calculation.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem unique_even_trace {x y p : ℤ} (hp : 0 < p) (ho : p % 2 = 1)
    (hx : -p < x ∧ x < p) (hy : -p < y ∧ y < p)
    (xe : x % 2 = 0) (ye : y % 2 = 0) (h : p ∣ x - y) :
    x = y := by
  obtain ⟨k, hk⟩ := h
  have h₁ : -2 < k := by
    by_contra! he
    have hl := mul_le_mul_of_nonneg_left he hp.le
    nlinarith
  have h₂ : k < 2 := by
    by_contra! he
    have hl := mul_le_mul_of_nonneg_left he hp.le
    nlinarith
  interval_cases k <;> norm_num at hk <;> omega

end Brocard.Draft.Frey
