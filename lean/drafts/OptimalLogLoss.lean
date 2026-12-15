import Mathlib

/-!
Claim B8.116. For a positive cutoff ratio t, log(t / (1+t)²)
is maximal only at t = 1 and its maximum is −log 4.

Uncompiled draft. This is the scalar step after the prime estimates.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Real

theorem log_tail_loss {ρ t : ℝ} (hρ : 0 < ρ) (ht : 0 < t) :
    ρ * log (t / (1 + t) ^ 2) ≤ -(ρ * log 4) ∧
      (ρ * log (t / (1 + t) ^ 2) = -(ρ * log 4) ↔ t = 1) := by
  have hx : 0 < t / (1 + t) ^ 2 := by positivity
  have hy : 0 < (4 : ℝ)⁻¹ := by norm_num
  have he : -(ρ * log 4) = ρ * log (4 : ℝ)⁻¹ := by rw [log_inv, mul_neg]
  rw [he]
  constructor
  · apply mul_le_mul_of_nonneg_left _ hρ.le
    apply (log_le_log_iff hx hy).mpr
    rw [div_le_iff₀ (by positivity)]
    nlinarith only [sq_nonneg (t - 1)]
  · constructor
    · intro h
      have hh := log_injOn_pos hx hy (mul_left_cancel₀ hρ.ne' h)
      have hg := (div_eq_iff (by positivity : (1 + t) ^ 2 ≠ 0)).mp hh
      apply sub_eq_zero.mp
      apply (sq_nonpos_iff _).mp
      linarith only [hg]
    · rintro rfl
      rw [show (1 : ℝ) / (1 + 1) ^ 2 = 4⁻¹ by norm_num]

end Brocard.Draft.Support
