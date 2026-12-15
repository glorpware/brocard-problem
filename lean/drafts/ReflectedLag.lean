import Mathlib

/-!
Claim C10.54. The coefficients of a polynomial times its reflection
give the autocorrelations of its coefficient vector.

Uncompiled draft. Coefficient comparison after spectral factorization.
Existence of the real factor remains in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset Polynomial

/-- The lower half of the product reads the shifts, starting from the middle. -/
theorem coeff_reflected_lag {R : Type*} [Semiring R] (P : R[X]) {k m : ℕ} (hk : k ≤ m) :
    (P * reflect m P).coeff (m - k) =
      ∑ j ∈ range (m - k + 1), P.coeff j * P.coeff (j + k) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  refine sum_congr rfl fun j hj => ?_
  have hj' := mem_range.mp hj
  change P.coeff j * (reflect m P).coeff (m - k - j) = _
  rw [coeff_reflect, revAt_le (show m - k - j ≤ m by omega),
    show m - (m - k - j) = j + k by omega]

end Brocard.Draft.Kernel
