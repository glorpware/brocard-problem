import Mathlib

/-!
Claim B8.26: a finite log-mass margin implies strict dominance of the
signed CRT modulus, even after cubing the residual capacity and squaring
the modulus. The analytic estimates giving the log-mass hypotheses are
not formalized. Draft; pinned toolchain not available.
-/

namespace Brocard.PrimeMatrix

theorem signed_modulus_margin {N F V : ℝ} (hN : 1 < N)
    (hF : 0 < F) (hV : 0 < V)
    (hf : Real.log N / 4 - Real.log N / 64 ≤ Real.log F)
    (hv : Real.log V ≤ Real.log N / 8 + Real.log N / 64) :
    V < F ∧ V^3 < F^2 := by
  have hL : 0 < Real.log N := Real.log_pos hN
  have h1 : Real.log V < Real.log F := by linarith
  have h2 : 3 * Real.log V < 2 * Real.log F := by linarith
  constructor
  · exact (Real.log_lt_log_iff hV hF).mp h1
  · apply (Real.log_lt_log_iff (pow_pos hV 3) (pow_pos hF 2)).mp
    rw [Real.log_pow, Real.log_pow]
    norm_num <;> linarith

end Brocard.PrimeMatrix
