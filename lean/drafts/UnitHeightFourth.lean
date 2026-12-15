import Mathlib

/-!
Claim A4.61. For the three pairs of integral exchange equations, K
divides h j⁴ − p q² and L divides j h⁴ + p² q. Neither h nor j has to
be a unit.

Uncompiled draft. The hypotheses here are just the equations and the
four coprimalities used for cancellation. They need no inequalities.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

variable {u v b c e f K L h j p q : ℤ}

theorem fourth_pair (hb : K * b = u ^ 2 - v * e) (hc : L * c = v ^ 2 - u * f)
    (hu : e * f * L - K ^ 2 = u * h) (hv : e * f * K + L ^ 2 = v * j)
    (hp : e * p = h * j + K * L ^ 2) (hq : f * q = h * j - K ^ 2 * L)
    (hKv : IsCoprime K v) (hKe : IsCoprime K e)
    (hLu : IsCoprime L u) (hLf : IsCoprime L f) :
    K ∣ h * j ^ 4 - p * q ^ 2 ∧ L ∣ j * h ^ 4 + p ^ 2 * q := by
  constructor
  · have hx : h * (u * q - e * L * j) = K * (-K * (q + e * L ^ 2)) := by
      linear_combination -q * hu + e * L * hq
    have hy : K ∣ h * (q ^ 2 - e * j ^ 3) := by
      apply (hKv.mul_right hKe).dvd_of_dvd_mul_left
      refine ⟨-K * (q + e * L ^ 2) * (u * q + e * L * j)
        - h * b * q ^ 2 - h * e ^ 3 * f * j ^ 2, ?_⟩
      linear_combination (u * q + e * L * j) * hx + h * q ^ 2 * hb + h * e ^ 2 * j ^ 2 * hv
    obtain ⟨t, ht⟩ := hy
    apply hKe.dvd_of_dvd_mul_left
    exact ⟨-j * t - L ^ 2 * q ^ 2, by linear_combination -j * ht - q ^ 2 * hp⟩
  · have hx : j * (v * p - f * K * h) = L * (L * (p + f * K ^ 2)) := by
      linear_combination -p * hv + f * K * hp
    have hy : L ∣ j * (p ^ 2 + f * h ^ 3) := by
      apply (hLu.mul_right hLf).dvd_of_dvd_mul_left
      refine ⟨L * (p + f * K ^ 2) * (v * p + f * K * h)
        - j * c * p ^ 2 + j * e * f ^ 3 * h ^ 2, ?_⟩
      linear_combination (v * p + f * K * h) * hx + j * p ^ 2 * hc - j * f ^ 2 * h ^ 2 * hu
    obtain ⟨t, ht⟩ := hy
    apply hLf.dvd_of_dvd_mul_left
    exact ⟨h * t - K ^ 2 * p ^ 2, by linear_combination h * ht + p ^ 2 * hq⟩

end Brocard.Draft.UnitHeight
