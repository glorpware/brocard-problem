import Mathlib.Tactic

/-!
Claim H3.39 — standalone UNBUILT scalar proof draft.
This file is not imported by the generated Lean project. It does not
verify polynomial coefficients, Laurent series, the lattice argument,
or finite sieve coverage. No successful kernel check is claimed.
-/

namespace Brocard.LaurentDraft

theorem auxiliary_error_identity
    (v w e : ℚ) (h : e = v ^ 2 - w ^ 2) :
    (v - w) * (v + w) = e := by
  rw [h]
  ring

theorem auxiliary_error_bound
    (v w e b : ℚ) (hv : 0 < v) (hw : 0 < w)
    (hb : 0 < b) (h : e = v ^ 2 - w ^ 2)
    (he : |e| ≤ b * v) :
    |v - w| < b := by
  have hp : 0 < v + w := by linarith
  have hid : |v - w| * (v + w) = |e| := by
    rw [← abs_of_pos hp, ← abs_mul, auxiliary_error_identity v w e h]
  by_contra! hbad
  have h1 := mul_le_mul_of_nonneg_right hbad (le_of_lt hp)
  have h2 := mul_pos hb hw
  nlinarith

end Brocard.LaurentDraft
