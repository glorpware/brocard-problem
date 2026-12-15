import Brocard.Analytic.SignedWindow

/-!
Claim B8.153. Two rows have all the layers of the earlier
factorial in common. At that base the exact block correlation
is bounded in terms of the index gap, for both orientations.

Uncompiled draft. This uses the C6.1 window bound with log (2i)
as the gap coefficient. It is asymptotic to log N on the
short windows and avoids replacing the prime weights.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Brocard.Analytic

theorem earlier_layer_bound {N i j : ℕ} {u v : ℤ}
    (hN : 4 ≤ N) (hbase : N ≤ i) (hij : i < j) (hstep : j ≤ 2 * i)
    (hu : FactorRoot i u) (hv : FactorRoot j v) :
    |blockCorrelation (i.factorial / 4) u v / (N : ℝ)| ≤
      ((j - i : ℕ) * Real.log (2 * (i : ℝ)) + Real.log 3) / N := by
  have hb : 0 ≤ (N : ℝ) := Nat.cast_nonneg _
  rw [abs_div, abs_of_nonneg hb]
  refine div_le_div_of_nonneg_right ?_ hb
  exact window_correlation_abs (H := j - i) (hN.trans hbase) (by omega)
    le_rfl (by omega) hij.le (by omega) hij.ne hu hv

end Brocard.Draft.Support
