import Mathlib

/-!
Claim I4.29. Rotating a summable family of nonnegative weights
indexed by the zeros costs at most its total mass. A remainder in
the translated explicit formula costs at most its norm in addition.

Uncompiled draft. Only the comparison is proved here. The explicit
formula, nonnegativity at the zeros, unit phases from Dirichlet GRH
and control of both remainders are inputs of the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

theorem translated_error {ι : Type*} (a : ι → ℝ) (z : ι → ℂ)
    (ha : ∀ i, 0 ≤ a i) (hz : ∀ i, ‖z i‖ = 1) (hs : Summable a)
    {P main R : ℂ} {T U : ℝ} (hT : (∑' i, a i) ≤ T) (hU : ‖R‖ ≤ U)
    (he : P - main = R - ∑' i, (a i : ℂ) * z i) :
    ‖P - main‖ ≤ T + U := by
  have h : (fun i => ‖(a i : ℂ) * z i‖) = a := by
    funext i
    rw [norm_mul, hz i, Complex.norm_of_nonneg (ha i), mul_one]
  have hs' : Summable (fun i => ‖(a i : ℂ) * z i‖) := by rw [h]; exact hs
  have ht : ‖∑' i, (a i : ℂ) * z i‖ ≤ T := by
    refine (norm_tsum_le_tsum_norm hs').trans ?_
    exact (congrArg (fun f : ι → ℝ => ∑' i, f i) h).le.trans hT
  rw [he, add_comm T]
  exact (norm_sub_le _ _).trans (add_le_add hU ht)

end Brocard.Draft.Split
