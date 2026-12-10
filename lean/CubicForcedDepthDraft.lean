import Mathlib

/-!
Standalone UNBUILT draft for A8.71, A8.72 and A8.76.
Only auxiliary scalar/trace identities. No analytic estimates,
Kummer theory or factorial lifting theorem is formalized here.
No full build or axiom audit was performed in this continuation.
-/

namespace Brocard.CubicForcedDepthDraft

theorem trace_factor (w : ℤ) :
    w^3 - 3*w + 2 = (w-1)^2*(w+2) := by
  ring

theorem trace_cube {R : Type*} [CommRing R] (x y : R)
    (h : x*y=1) :
    (x+y)^3 - 3*(x+y) = x^3+y^3 := by
  calc
    (x+y)^3 - 3*(x+y) =
        x^3+y^3+3*(x+y)*(x*y-1) := by ring
    _ = x^3+y^3 := by rw [h]; ring

theorem log_depth (n t l d k : ℝ) (hn : 0 < n) (hk : 0 < k)
    (hd : n*l/3 < d) (hkl : 3*t ≤ k*l) : n*t < k*d := by
  have hh := mul_le_mul_of_nonneg_left hkl (le_of_lt hn)
  have h1 : n*t ≤ k*(n*l/3) := by nlinarith
  exact lt_of_le_of_lt h1 (mul_lt_mul_of_pos_left hd hk)

theorem tail_contradiction (n t F W : ℝ)
    (hF : F ≤ n*t) (hW : n*t/6+n ≤ W)
    (hcap : 6*W ≤ F+7*Real.log 2)
    (hmargin : 7*Real.log 2 < 6*n) : False := by
  linarith

end Brocard.CubicForcedDepthDraft
