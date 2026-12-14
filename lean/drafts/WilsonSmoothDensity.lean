import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

/-!
Draft supporting B3.73--B3.80, 2026-12-13.

UNVERIFIED: Lean 4.24.0 and Lake are absent in the execution environment.
This file is intentionally outside Brocard.lean and Audit.lean. No claim is
promoted to formalized. It records the logarithmic pair inequality and the
elementary extension used by the written proof; it does not formalize the
prime-number-theorem moments or the asymptotic Wilson independence argument.

The logarithm lemma was located in the pinned Mathlib source, revision
f897ebcf72cd16f89ab4577d0c826cd14afaafc7, Log/Basic.lean.
There are no project axioms or proof placeholders in this draft.
-/

namespace Brocard.WilsonSmoothDensityDraft

/-- The entropy remainder used to pay for a pair of prime factors. -/
theorem entropy_nonnegative (z : ℝ) (hz : 0 < z) :
    0 ≤ z - 1 - Real.log z := by
  exact sub_nonneg.mpr (Real.log_le_sub_one_of_pos hz)

/-- A nonnegative multiple of the entropy remainder is nonnegative. -/
theorem weighted_entropy_nonnegative (b z : ℝ) (hb : 0 ≤ b) (hz : 0 < z) :
    0 ≤ b * (z - 1 - Real.log z) := by
  exact mul_nonneg hb (entropy_nonnegative z hz)

/-- The continuous prime charge in the written argument. -/
noncomputable def primeCost (b p t : ℝ) : ℝ :=
  (p - b) ^ 2 - (p - t) ^ 2 + b * max (Real.log (b / t)) 0

/-- Removing the positive parts gives the entropy identity exactly. -/
theorem pair_identity (b p x y : ℝ) (hb : 0 < b) (hx : 0 < x)
    (hy : 0 < y) (hp : 2 * p = 1 + b + Real.log (2 * b)) :
    ((p - b) ^ 2 - (p - x) ^ 2 + b * Real.log (b / x)) +
      ((p - b) ^ 2 - (p - y) ^ 2 + b * Real.log (b / y)) -
      ((p - b) ^ 2 - (p - x - y) ^ 2) =
      b * ((2 * x * y / b) - 1 - Real.log (2 * x * y / b)) := by
  have ht : (2 : ℝ) ≠ 0 := by norm_num
  have hp' : p = (1 + b + Real.log (2 * b)) / 2 := by linarith
  rw [hp', Real.log_mul ht hb.ne', Real.log_div hb.ne' hx.ne',
    Real.log_div hb.ne' hy.ne',
    Real.log_div (mul_ne_zero (mul_ne_zero ht hx.ne') hy.ne') hb.ne',
    Real.log_mul (mul_ne_zero ht hx.ne') hy.ne', Real.log_mul ht hx.ne']
  field_simp [hb.ne'] <;> ring

/-- Two prime factors satisfy the charge inequality at every positive size. -/
theorem pair_prime_cost (b p x y : ℝ) (hb : 0 < b) (hx : 0 < x)
    (hy : 0 < y) (hp : 2 * p = 1 + b + Real.log (2 * b)) :
    (p - b) ^ 2 - (primeCost b p x + primeCost b p y) ≤
      (p - x - y) ^ 2 := by
  have hz : 0 < 2 * x * y / b := by positivity
  have he := weighted_entropy_nonnegative b (2 * x * y / b) hb.le hz
  have hi := pair_identity b p x y hb hx hy hp
  have hcx : b * Real.log (b / x) ≤ b * max (Real.log (b / x)) 0 :=
    mul_le_mul_of_nonneg_left (le_max_left _ _) hb.le
  have hcy : b * Real.log (b / y) ≤ b * max (Real.log (b / y)) 0 :=
    mul_le_mul_of_nonneg_left (le_max_left _ _) hb.le
  dsimp [primeCost]
  nlinarith

/-- Adding another factor of size at least 1/2 cannot reduce the residual
once there are two factors and p is at most 5/4. -/
theorem squared_residual_monotone (p s t : ℝ) (hp : p ≤ 5 / 4)
    (hs : 1 ≤ s) (ht : 1 / 2 ≤ t) :
    (p - s) ^ 2 ≤ (p - s - t) ^ 2 := by
  have hfirst : 0 ≤ t := by linarith
  have hsecond : 0 ≤ 2 * s - 2 * p + t := by linarith
  have hproduct := mul_nonneg hfirst hsecond
  nlinarith

/-- The inductive step for every longer list of prime factors. -/
theorem extend_prime_cost (a p s t charge extra : ℝ)
    (hp : p ≤ 5 / 4) (hs : 1 ≤ s) (ht : 1 / 2 ≤ t)
    (hextra : 0 ≤ extra) (hpair : a - charge ≤ (p - s) ^ 2) :
    a - (charge + extra) ≤ (p - s - t) ^ 2 := by
  have hstep := squared_residual_monotone p s t hp hs ht
  linarith

/-- The numerical comparison of the two density constants is exact. -/
theorem density_constants_improve :
    (4247 / 10000 : ℚ) < 17 / 40 ∧ (2211 / 5000 : ℚ) < 4 / 9 := by
  norm_num

#print axioms entropy_nonnegative
#print axioms pair_prime_cost
#print axioms extend_prime_cost
#print axioms density_constants_improve

end Brocard.WilsonSmoothDensityDraft
