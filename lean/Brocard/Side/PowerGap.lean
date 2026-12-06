import Mathlib

/-!
Claim N2.1: if 0 ≤ u < v then v^(r+1) − u^(r+1) ≥ v^r.
-/

namespace Brocard.RatioGap

/-- Two distinct nonnegative integer powers have a gap of at least the
    penultimate power of the larger base. -/
theorem gap_of_lt {u v : ℤ} (hu : 0 ≤ u) (huv : u < v) (r : ℕ) :
    v ^ r ≤ v ^ (r+1) - u ^ (r+1) := by
  have hv : 0 ≤ v := by omega
  have hpow := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hu huv.le r) hu
  have hstep := mul_le_mul_of_nonneg_right (show u+1 ≤ v by omega) (pow_nonneg hv r)
  rw [pow_succ, pow_succ]
  nlinarith

end Brocard.RatioGap
