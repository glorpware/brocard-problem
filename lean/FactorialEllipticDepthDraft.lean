/-!
E6 round-three auxiliary proof attempts.
DRAFT: Lean 4.24.0 / pinned Mathlib not accessible in this runtime.
Not imported or registered, and no successful build/axiom audit is claimed.
The complete analytic, abc and elliptic results are NOT formalized here.
-/
import Mathlib

namespace Brocard.E6DepthDraft

theorem cap_sub (k l : ℕ) (hk : 1 ≤ k) (hl : 1 ≤ l) :
    k - 1 - (k - l) = min (k - 1) (l - 1) := by
  omega

theorem cross_rank_cap (k l m : ℕ) (hk : 1 ≤ k) (hl : 1 ≤ l)
    (hm : m ≤ k - 1) :
    k - 1 - max (k - l) m =
      min (k - 1) (l - 1) - (m - (k - l)) := by
  omega

theorem cross_rank_error (k l m : ℕ) (hk : 1 ≤ k) (hl : 1 ≤ l)
    (hm : m ≤ k - 1) :
    min (k - 1) (l - 1) - (k - 1 - max (k - l) m) ≤ m := by
  omega

theorem exponent_excess (e : ℕ) (he : 2 ≤ e) : e ≤ 2 * (e - 1) := by
  omega

theorem quartic_sum (a b c d : ℤ)
    (hc : c^2 = a^2 - 6*b^2) (hd : d^2 = a^2 + 6*b^2) :
    36*b^4 + c^2*d^2 = a^4 := by
  rw [hc, hd]
  ring

theorem differential_product (u v : ℤ) :
    ((u+v)*(u*v-36))^2 - 4*(u^3-36*u)*(v^3-36*v) =
      (u-v)^2*(u*v+36)^2 := by
  ring

end Brocard.E6DepthDraft
