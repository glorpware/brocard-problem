import Mathlib
import Brocard.Gamma.LogIsolation

/-!
Claim K1.3: a strict logarithmic inequality is equivalent to m^k = n! + p.
-/

namespace Brocard.GammaLog

open Real

/-- In the positive integers of a fixed power degree, the exclusion radius
is k times that of the base. -/
theorem power_base_log_isolation {a b : ℤ} {k : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hk : 0 < k) :
    |log ((b : ℝ) ^ k) - log ((a : ℝ) ^ k)| <
      (k : ℝ) * log (((a : ℝ) + 1) / a) ↔ b = a := by
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  rw [log_pow, log_pow, ← mul_sub, abs_mul, abs_of_pos hk', mul_lt_mul_iff_right₀ hk']
  exact integer_log_isolation ha hb

/-- Apply the optimal integer log certificate directly to the equation with a signed shift. -/
theorem factorial_power_certificate (n k : ℕ) {m p : ℤ}
    (hm : 0 < m) (hT : 0 < (n.factorial : ℤ) + p) :
    |(k : ℝ) * log (m : ℝ) - log (Gamma ((n : ℝ) + 1) + p)| <
      log ((Gamma ((n : ℝ) + 1) + p + 1) / (Gamma ((n : ℝ) + 1) + p)) ↔
        m ^ k = (n.factorial : ℤ) + p := by
  simpa only [Gamma_nat_eq_factorial, Int.cast_add, Int.cast_natCast, Int.cast_pow, log_pow]
    using integer_log_isolation hT (pow_pos hm k)

end Brocard.GammaLog
