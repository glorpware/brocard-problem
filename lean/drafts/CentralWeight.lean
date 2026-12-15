import Mathlib

/-!
Claim E3.142. At conductor 89478480 the exponential weight q
lies between zero and one and satisfies q^12800 < 1-q.

Uncompiled draft. The tail check uses exp(1) > 8/3 and
the exact comparison (8/3)^8 > 1601.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Real

theorem central_weight :
    let q := exp (-(2 * π / √89478480))
    0 < q ∧ q < 1 ∧ q^12800 < 1-q := by
  let u := 2 * π / √89478480
  have hu : (1 : ℝ) / 1600 < u := by
    have hs : √(89478480 : ℝ) < 9600 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
    apply (lt_div_iff₀ (by positivity : 0 < √(89478480 : ℝ))).mpr
    linarith only [pi_gt_three, hs]
  have hq : exp (-u) < 1600/1601 := by
    rw [exp_neg, inv_lt_iff_one_lt_mul₀ (exp_pos u)]
    linarith only [hu, add_one_le_exp u]
  have he : 1601 < exp ((12800 : ℕ) * u) := calc
    (1601 : ℝ) < (8/3 : ℝ)^8 := by norm_num
    _ ≤ (exp 1)^8 :=
      pow_le_pow_left₀ (by norm_num) (by linarith only [exp_one_gt_d9]) 8
    _ ≤ exp ((12800 : ℕ) * u) := by
      rw [← exp_nat_mul, exp_le_exp]
      push_cast
      linarith only [hu]
  change 0 < exp (-u) ∧ exp (-u) < 1 ∧ exp (-u)^12800 < 1 - exp (-u)
  refine ⟨exp_pos _, by linarith only [hq], ?_⟩
  calc
    _ = 1 / exp ((12800 : ℕ) * u) := by
      rw [← exp_nat_mul, mul_neg, exp_neg, one_div]
    _ < 1 / (1601 : ℝ) := one_div_lt_one_div_of_lt (by norm_num) he
    _ < _ := by linarith only [hq]

end Brocard.Draft.Frey
