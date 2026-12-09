import Mathlib

/-!
Standalone draft for J8.16 and J8.17: elementary capacity algebra.
The abc, valuation, asymptotic and CRT premises are not formalized here.
This file is not imported by Brocard.lean and has not been compiled.
-/

namespace Brocard.SmoothMassDraft

theorem capacity_inequality {k gamma delta A B u v : ℝ}
    (hu : u ≤ (1 - gamma) / k - A)
    (hv : v ≤ delta - gamma - B)
    (habc : 1 - gamma ≤ u + v) :
    A + B ≤ delta - (1 - 1 / k + gamma / k) := by
  rw [sub_div] at hu
  linarith

theorem boundary_saturation {c d A B u v : ℝ}
    (hu : u ≤ c - A) (hv : v ≤ d - B)
    (hsum : c + d - A - B ≤ u + v) :
    u = c - A ∧ v = d - B := by
  constructor <;> linarith

end Brocard.SmoothMassDraft
