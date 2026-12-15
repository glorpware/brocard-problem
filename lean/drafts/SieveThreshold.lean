import Mathlib

/-!
Claim E3.113. Beyond the moving logarithmic threshold the
contribution from larger primes fits in the divisor budget.

Uncompiled draft. L = log X, l = log L and θ = exp (-h). The
prime-sum estimate for log D includes the separate bound on the
small primes. The choice of C and all onsets are external.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Real

theorem threshold_cost {K D L l h θ C : ℝ}
    (hk : 0 ≤ K) (hc : 1 ≤ C) (hh : C ≤ h) (hL : 0 ≤ L)
    (ht : θ = exp (-h)) (hc' : K * exp (2 - C) ≤ 1 / 8)
    (hmin : h + C ≤ θ * l)
    (hD : log D ≤ θ ^ 2 * L / (8 * h) +
      K * L * exp (-(θ * (1 - 1 / h)) * l) / l) :
    4 * log D ≤ θ ^ 2 * L / h := by
  have ht' : 0 < θ := by rw [ht]; exact exp_pos _
  have hh' : 0 < h := by linarith
  have hl : 0 < l := pos_of_mul_pos_right (by linarith : 0 < θ * l) ht'.le
  have hu : (h + C) * (1 / h) ≤ 2 := by
    rw [← mul_div_assoc, mul_one, div_le_iff₀ hh']
    linarith
  have hn : 0 ≤ 1 - 1 / h :=
    sub_nonneg.mpr ((div_le_one hh').mpr (hc.trans hh))
  have he : exp (-(θ * (1 - 1 / h)) * l) ≤ exp (2 - C) * θ := by
    rw [ht, ← exp_add, exp_le_exp, ← ht]
    linarith only [hu, mul_le_mul_of_nonneg_right hmin hn]
  have h₁ : K * L * exp (-(θ * (1 - 1 / h)) * l) ≤ θ * L / 8 := by
    linarith only [mul_le_mul_of_nonneg_left he (mul_nonneg hk hL),
      mul_le_mul_of_nonneg_right hc' (mul_nonneg ht'.le hL)]
  have h₂ : K * L * exp (-(θ * (1 - 1 / h)) * l) / l ≤ θ ^ 2 * L / (8 * h) := by
    rw [div_le_div_iff₀ hl (by positivity)]
    have hsmall : h ≤ θ * l := by linarith only [hmin, hc]
    linarith only [mul_le_mul_of_nonneg_right h₁ hh'.le,
      mul_le_mul_of_nonneg_left hsmall (mul_nonneg ht'.le hL)]
  have heq : θ ^ 2 * L / h = 8 * (θ ^ 2 * L / (8 * h)) := by
    field_simp <;> ring
  rw [heq]
  linarith only [hD, h₂]

end Brocard.Draft.QuadraticSieve
