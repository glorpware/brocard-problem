import Mathlib

/-!
Claim A6.29: scalar large-prime Pell capacity contradiction.
Draft, not built or audited. The two mass estimates are hypotheses.
-/

namespace Brocard.PellIndex

theorem large_prime_capacity_margin {q ell M : ℝ} (hq : 17 ≤ q)
    (hell : 11 ≤ ell) (hlow : (q - 2) * (ell - 1) ≤ (q - 1) * M)
    (hhigh : (q - 1) * M ≤ 4 * q + (41 / 5) * (ell - 3)) : False := by
  have hcross : 0 ≤ (q - 17) * (ell - 11) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith only [hq, hell, hlow, hhigh, hcross]

end Brocard.PellIndex
