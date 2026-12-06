import Mathlib

/-!
Claim I4.3: second and fourth moments of a sum of independent fair signed weights.
-/

namespace Brocard.PrimePartition

/-- Expectation of a test function at a signed sum of the supplied weights. -/
noncomputable def signMean : List ℝ → (ℝ → ℝ) → ℝ → ℝ
  | [], f, z => f z
  | a::as, f, z => (signMean as f (z+a) + signMean as f (z-a))/2

/-- Exact second moment with an arbitrary displacement of the origin. -/
theorem sign_second (weights : List ℝ) (z : ℝ) :
    signMean weights (fun x => x^2) z =
      z^2 + (weights.map (fun a => a^2)).sum := by
  induction weights generalizing z with
  | nil => simp [signMean]
  | cons a as ih =>
    simp only [signMean, ih, List.map_cons, List.sum_cons]
    ring

/-- For zero displacement, subtracting three times the squared variance
leaves the negative of twice the sum of the fourth powers of all weights. -/
theorem sign_fourth (weights : List ℝ) (z : ℝ) :
    let V := (weights.map (fun a => a^2)).sum
    signMean weights (fun x => x^4) z =
      z^4 + 6*z^2*V + 3*V^2 - 2*(weights.map (fun a => a^4)).sum := by
  induction weights generalizing z with
  | nil => simp [signMean]
  | cons a as ih =>
    simp only [signMean, ih, List.map_cons, List.sum_cons]
    ring

end Brocard.PrimePartition
