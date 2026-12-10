import Mathlib

/-!
Claim A10.44: exact polynomial margins for the conditional Chebotarev cutoff.

This checks rational arithmetic only. The analytic estimate, the logarithmic
inequalities, GRH, and their application to number fields are not hypotheses or
conclusions of this theorem. They are in the written proof of A10.41.
-/

namespace Brocard.ChebotarevWindow

/-- The polynomial dominating the Chebotarev error and excluded prime powers. -/
noncomputable def cutoffPolynomial (t : ℝ) : ℝ :=
  (163 / 192 : ℝ) * t ^ 2 + (1769 / 192 : ℝ) * t + 22

/-- The endpoint, derivative margin, and an alternative Taylor-polynomial
comparison used to certify the scalar cutoff at `2^16`. -/
theorem cutoff_polynomial_certificate :
    cutoffPolynomial (56 / 5) = (46337 / 200 : ℝ) ∧
    cutoffPolynomial (56 / 5) < 256 ∧
    (∀ t : ℝ, 0 ≤ t →
      0 < cutoffPolynomial t / 2 - ((163 / 96 : ℝ) * t + 1769 / 192)) ∧
    (∀ u : ℝ, 0 ≤ u →
      cutoffPolynomial (56 / 5 + u) < 256 * (1 + u / 2 + u ^ 2 / 8)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [cutoffPolynomial]
  · norm_num [cutoffPolynomial]
  · intro t ht
    unfold cutoffPolynomial
    nlinarith [sq_nonneg t]
  · intro u hu
    unfold cutoffPolynomial
    nlinarith [sq_nonneg u]

end Brocard.ChebotarevWindow
