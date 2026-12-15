import Mathlib

/-!
Claim C10.58. One integer product per row recovers all the residuals
of the triangular test, by reading consecutive coefficients.

Uncompiled draft. Proves the coefficient rule for every row and lag,
including empty rows. The numerical run remains separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset Polynomial

/-- Read the diagonal at i and the t-th shift at i+t. -/
theorem coeff_residual (F Z : ℤ[X]) (P : ℤ) (f z : ℕ → ℤ) (i t : ℕ)
    (h0 : F.coeff 0 = P) (hf : ∀ j < i, F.coeff (j + 1) = - f (j + 1))
    (hend : ∀ j > i, F.coeff j = 0)
    (hz : ∀ s ≤ i + t, Z.coeff s = z (Nat.dist s i)) :
    (F * Z).coeff (i + t) =
      P * z t - ∑ j ∈ range i, f (j + 1) * z (Nat.dist t (j + 1)) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  change (∑ j ∈ range (i + t + 1), F.coeff j * Z.coeff (i + t - j)) = _
  trans ∑ j ∈ range (i + 1), F.coeff j * Z.coeff (i + t - j)
  · symm
    refine sum_subset (range_mono (by omega)) ?_
    intro j _ hj
    rw [mem_range] at hj
    rw [hend j (by omega), zero_mul]
  · rw [sum_range_succ', h0, Nat.sub_zero, hz _ le_rfl,
      Nat.dist_eq_sub_of_le_right (Nat.le_add_right i t),
      Nat.add_sub_cancel_left, add_comm, sub_eq_add_neg, ← Finset.sum_neg_distrib]
    congr 1
    refine sum_congr rfl fun j hj => ?_
    have hj' := mem_range.mp hj
    have hdist : Nat.dist (i + t - (j + 1)) i = Nat.dist t (j + 1) := by
      unfold Nat.dist
      omega
    rw [hf _ hj', hz _ (by omega), hdist, neg_mul]

end Brocard.Draft.Kernel
