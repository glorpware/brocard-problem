-- --- Imports --- --

import drafts.TraceClassification.Quarter
import drafts.ConditionalHeight.Analytic

/-!
Claim E8.23. Any solution n! + 1 = m² with n at least
100000 would violate the arithmetic trace inequality at the eligible trace 2m.

The lower bound on the quarter factorial does not assume the trace inequality.
This file needs neither the finite sieve nor the external source of H.
-/

set_option autoImplicit false

namespace Brocard.Draft.TraceClassification

open Brocard.Draft.ConditionalHeight
open Brocard.Draft.ConditionalHeight.Traces
open Real

variable {n m N : ℕ}

-- --- The opposite strict inequality --- --

----------------------------------------------------------------
/-- The factorial gap exceeds either power of two allowed by E8.22. -/
theorem threshold_lt_quarter (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    threshold N < N := by
  have hN := (large_exponents hn hF).1
  have ht := threshold_pos N
  have hb : (allowance N : ℝ) ≤ 92 := by
    unfold allowance
    split <;> norm_num
  have hu := mul_le_mul_of_nonneg_right hb (log_nonneg (by norm_num : (1 : ℝ) ≤ 2))
  have h : (threshold N : ℝ) < (N : ℝ) := by
    apply (log_lt_log_iff (by positivity) (by positivity)).mp
    rw [log_threshold]
    linarith only [hu, log_two_bounds.2, factorial_gap hn hF,
      show (0 : ℝ) ≤ n from Nat.cast_nonneg _]
  exact_mod_cast h

-- --- A counterexample would have to occur at this trace --- --

----------------------------------------------------------------
/-- The factorial supplies the cutoff and the exponent at three for the same trace. -/
theorem candidate_breaks_trace (hn : 100000 ≤ n) (hs : n.factorial + 1 = m ^ 2) :
    2 ^ 36 ≤ 2 * m ∧ ¬4 ∣ 2 * m ∧ 5 ≤ (disc (2 * m)).factorization 3 ∧
      ¬ProductBound (2 * m) := by
  obtain ⟨N, hF⟩ := (Nat.dvd_factorial (by decide) (by omega) : 4 ∣ n.factorial)
  obtain ⟨hN, h₂, h₃⟩ := large_exponents hn hF
  have hsize : 2 ^ 68 ≤ N := by
    apply Nat.le_of_dvd hN
    exact (Nat.prime_two.pow_dvd_iff_le_factorization hN.ne').mpr (by omega)
  have hm : m ^ 2 = 4 * N + 1 := by rw [← hs, hF]
  obtain ⟨hk, hd, hΔ⟩ := trace_data hsize hm
  have ht : 5 ≤ (disc (2 * m)).factorization 3 := by
    have hdiv : N ∣ disc (2 * m) := by rw [hΔ]; exact dvd_mul_left N 16
    have hp := disc_pos (by omega : 2 < 2 * m)
    exact h₃.trans ((Nat.factorization_le_iff_dvd hN.ne' hp.ne').mpr hdiv 3)
  refine ⟨hk, hd, ht, ?_⟩
  intro hb
  exact lt_asymm (quarter_lt_threshold hsize hm hb) (threshold_lt_quarter hn hF)

end Brocard.Draft.TraceClassification
