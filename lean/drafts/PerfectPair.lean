import Mathlib

/-!
Claim E3.149. For an alternating pair with pairing of
order d, every integral relation with natural coefficients
has both coefficients divisible by d. The same holds for
a combination orthogonal to both generators.

Uncompiled draft. When the generators are killed by d
this checks independence and nondegeneracy on their span.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem pair_coefficients {A D : Type*} [AddCommGroup A] [AddCommGroup D]
    (b : A →+ A →+ D) (x y : A)
    (hx : b x x = 0) (hy : b y y = 0) (hs : b y x = - b x y)
    {m n : ℕ} (h₁ : b x (m • x + n • y) = 0) (h₂ : b y (m • x + n • y) = 0) :
    addOrderOf (b x y) ∣ m ∧ addOrderOf (b x y) ∣ n := by
  constructor
  · rw [addOrderOf_dvd_iff_nsmul_eq_zero]
    simpa only [map_add, map_nsmul, hy, hs, smul_zero, add_zero, smul_neg,
      neg_eq_zero] using h₂
  · rw [addOrderOf_dvd_iff_nsmul_eq_zero]
    simpa only [map_add, map_nsmul, hx, smul_zero, zero_add] using h₁

end Brocard.Draft.Frey
