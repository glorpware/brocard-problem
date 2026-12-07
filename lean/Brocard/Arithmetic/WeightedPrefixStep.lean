import Mathlib

/-!
Claim A8.41: one discrete partial-summation step under a linear plus
square-root prefix bound. Draft, not built or audited.
-/

namespace Brocard.OddCapacity

theorem weighted_prefix_step {r P α β : ℝ} (hr : 0 < r)
    (ha : 0 ≤ α) (hb : 0 ≤ β) (hP : P ≤ α * r + β * Real.sqrt r) :
    P / r - P / (r + 1) ≤
      α * (Real.log (r + 1) - Real.log r) +
      2 * β * (1 / Real.sqrt r - 1 / Real.sqrt (r + 1)) := by
  have hrp : 0 < r + 1 := by positivity
  set s := Real.sqrt r with hs
  set t := Real.sqrt (r + 1) with ht
  have hs0 : 0 < s := Real.sqrt_pos.2 hr
  have ht0 : 0 < t := Real.sqrt_pos.2 hrp
  have hs2 : s ^ 2 = r := Real.sq_sqrt hr.le
  have ht2 : t ^ 2 = r + 1 := Real.sq_sqrt hrp.le
  have hst : s ≤ t := Real.sqrt_le_sqrt (by linarith)
  have hfrac : 1 / r - 1 / (r + 1) = 1 / (r * (r + 1)) := by
    field_simp [hr.ne', hrp.ne'] <;> ring
  have hfrac0 : 0 ≤ 1 / r - 1 / (r + 1) := by
    rw [hfrac]
    positivity
  have h1 : r * (1 / r - 1 / (r + 1)) = 1 / (r + 1) := by
    rw [hfrac]
    field_simp [hr.ne', hrp.ne']
  have h2 : s * (1 / r - 1 / (r + 1)) = 1 / (s * (r + 1)) := by
    rw [hfrac]
    field_simp [hr.ne', hrp.ne', hs0.ne'] <;> nlinarith only [hs2]
  have hlog := Real.log_le_sub_one_of_pos (div_pos hr hrp)
  rw [Real.log_div hr.ne' hrp.ne'] at hlog
  have hrdiv : r / (r + 1) = 1 - 1 / (r + 1) := by
    field_simp [hrp.ne'] <;> ring
  rw [hrdiv] at hlog
  have hlog' : 1 / (r + 1) ≤ Real.log (r + 1) - Real.log r := by linarith
  have hdiff : (t - s) * (t + s) = 1 := by nlinarith only [hs2, ht2]
  have hprod : 1 ≤ 2 * t * (t - s) := calc
    1 = (t - s) * (t + s) := hdiff.symm
    _ ≤ (t - s) * (2 * t) :=
      mul_le_mul_of_nonneg_left (by linarith) (sub_nonneg.mpr hst)
    _ = _ := by ring
  have hsqrt : 1 / (s * (r + 1)) ≤ 2 * (1 / s - 1 / t) := by
    apply (mul_le_mul_right₀ (mul_pos hs0 hrp)).mp
    have hl : 1 / (s * (r + 1)) * (s * (r + 1)) = 1 := by
      field_simp [hs0.ne', hrp.ne']
    have hh : 2 * (1 / s - 1 / t) * (s * (r + 1)) =
        2 * t * (t - s) := by
      rw [← ht2]
      field_simp [hs0.ne', ht0.ne'] <;> ring
    rw [hl, hh]
    exact hprod
  calc
    P / r - P / (r + 1) = P * (1 / r - 1 / (r + 1)) := by ring
    _ ≤ (α * r + β * s) * (1 / r - 1 / (r + 1)) :=
      mul_le_mul_of_nonneg_right hP hfrac0
    _ = α * (1 / (r + 1)) + β * (1 / (s * (r + 1))) := by
      rw [add_mul, mul_assoc α, mul_assoc β, h1, h2]
    _ ≤ α * (Real.log (r + 1) - Real.log r) +
        β * (2 * (1 / s - 1 / t)) :=
      add_le_add (mul_le_mul_of_nonneg_left hlog' ha)
        (mul_le_mul_of_nonneg_left hsqrt hb)
    _ = _ := by ring

end Brocard.OddCapacity
