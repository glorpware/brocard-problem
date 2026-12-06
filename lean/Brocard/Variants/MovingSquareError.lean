import Mathlib

/-!
Claim H5.2: if x² and y² are within H of F and G = F/R, then √R·y is within (R + 1)H/x of x
(in the cross-multiplied form).
-/

namespace Brocard.KnownBounds

/-- Comparing two independent approximate square roots. The two offsets can vary
arbitrarily. When R = n!/(n-j)!, multiply the unsquared approximation by n^(j/2)
to obtain the nearby rational used in the Padé argument. -/
theorem moving_square_error {F G R x y H : ℝ} (hR : 0 ≤ R) (hFG : R*G=F)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (h1 : |x^2-F| ≤ H) (h2 : |y^2-G| ≤ H) :
    |Real.sqrt R*y-x| * x ≤ (R+1)*H := by
  have hxy : 0 ≤ Real.sqrt R*y+x := by positivity
  calc
    |Real.sqrt R*y-x| * x ≤ |Real.sqrt R*y-x| * (Real.sqrt R*y+x) := by
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      exact le_add_of_nonneg_left (mul_nonneg (Real.sqrt_nonneg _) hy)
    _ = |R*y^2-x^2| := by
      rw [← abs_of_nonneg hxy, ← abs_mul,
        show (Real.sqrt R*y-x)*(Real.sqrt R*y+x) = (Real.sqrt R*y)^2-x^2 by ring,
        mul_pow, Real.sq_sqrt hR]
    _ = |R*(y^2-G) + (F-x^2)| := by rw [← hFG]; ring_nf
    _ ≤ |R*(y^2-G)| + |F-x^2| := abs_add_le _ _
    _ = R*|y^2-G| + |x^2-F| := by rw [abs_mul, abs_of_nonneg hR, abs_sub_comm F]
    _ ≤ R*H+H := add_le_add (mul_le_mul_of_nonneg_left h2 hR) h1
    _ = (R+1)*H := by ring

end Brocard.KnownBounds
