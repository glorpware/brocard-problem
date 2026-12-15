import Brocard.Probability.SignMoments

/-!
Claim I4.27. The logarithm of the mean exponential of a finite sum
of independent fair signs times real weights is a sum of log coshes.

Uncompiled draft. Uses the existing finite probability experiment.
The prime estimates and passage to the limiting integrals are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

open Real Brocard.PrimePartition

private theorem sign_exp (weights : List ℝ) (t z : ℝ) :
    signMean weights (fun x => exp (t * x)) z =
      exp (t * z + (weights.map fun a => log (cosh (t * a))).sum) := by
  induction weights generalizing z with
  | nil => simp [signMean]
  | cons a weights ih =>
    let W := (weights.map fun a => log (cosh (t * a))).sum
    rw [signMean, ih, ih]
    change (exp (t * (z + a) + W) + exp (t * (z - a) + W)) / 2 =
      exp (t * z + (log (cosh (t * a)) + W))
    rw [show t * (z + a) + W = (t * z + W) + t * a by ring,
      show t * (z - a) + W = (t * z + W) + -(t * a) by ring,
      show t * z + (log (cosh (t * a)) + W) = (t * z + W) + log (cosh (t * a)) by ring,
      exp_add (t * z + W) (t * a), exp_add (t * z + W) (-(t * a)),
      exp_add (t * z + W) (log _), exp_log (cosh_pos _), cosh_eq]
    ring

theorem signed_log_moment (weights : List ℝ) (t : ℝ) :
    log (signMean weights (fun x => exp (t * x)) 0) =
      (weights.map fun a => log (cosh (t * a))).sum := by
  rw [sign_exp, log_exp, mul_zero, zero_add]

end Brocard.Draft.Split
