/- R1.20 draft helper: quadratic Taylor perturbation and a scalar
Bézout identity. Not built or audited in this execution environment.
These identities are not the full finite-precision theorem. -/
import Mathlib

namespace Brocard.PolynomialProbePerturbation

theorem quadratic_taylor (a b c x z : ℤ) :
    a * (x + z)^2 + b * (x + z) + c =
      (a * x^2 + b * x + c) + z * (2 * a * x + b) + z^2 * a := by
  ring

theorem bezout_common_divisor (a b f g C d : ℤ)
    (h : a * f + b * g = C) (hf : d ∣ f) (hg : d ∣ g) : d ∣ C := by
  obtain ⟨u, hu⟩ := hf
  obtain ⟨v, hv⟩ := hg
  refine ⟨a * u + b * v, ?_⟩
  rw [← h, hu, hv]
  ring

end Brocard.PolynomialProbePerturbation
