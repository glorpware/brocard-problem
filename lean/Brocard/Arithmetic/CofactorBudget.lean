import Mathlib

/-!
Claim A9.4: the inequalities that force a large cofactor s when the Pell index is 3 or more,
from assumed bounds on the logarithms.
-/

namespace Brocard.Stability

/-- Purely ordered part of the cofactor bound, with L=log(n!), B=log(s),
V=log(A), and M the odd block mass after exceptional-prime losses. -/
theorem cofactor_budget {L B V M K : ℝ} (hk : 1 ≤ K)
    (hm : M ≤ V + 2*B) (hg : K*V ≤ L - 2*B) :
    K*M - L ≤ 2*(K-1)*B := by
  have h := mul_le_mul_of_nonneg_left hm (by linarith : 0 ≤ K)
  linarith

/-- A high-index solution requires a square cofactor of logarithmic size at least
L/8 - 3e/4 when the retained odd mass is at least L/2-e. -/
theorem triple_cofactor_threshold {L B V e : ℝ}
    (hm : L/2-e ≤ V+2*B) (hg : 3*V ≤ L-2*B) : L/8-3*e/4 ≤ B := by
  linarith

end Brocard.Stability
