import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

/-! Claim C5.8. A uniform logarithmic margin in the fixed-gap estimate. -/

namespace Brocard.Analytic

private theorem log_base_le : Real.log (1000000004 : ℝ) ≤ 20.724 := by
  have hs : (10.0001 : ℝ) ≤
      ∑ i ∈ Finset.range 11, (20.724 / 9 : ℝ) ^ i / i.factorial := by
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have he := hs.trans (Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 20.724 / 9) 11)
  apply (Real.log_le_iff_le_exp (by norm_num)).mpr
  calc
    (1000000004 : ℝ) ≤ (10.0001 : ℝ) ^ 9 := by norm_num
    _ ≤ Real.exp (20.724 / 9) ^ 9 := pow_le_pow_left₀ (by norm_num) he _
    _ = Real.exp 20.724 := by rw [← Real.exp_nat_mul]; norm_num

/-- The bound holds over the entire real half-line starting at one billion. -/
theorem fixed_gap_log_margin {n : ℝ} (hn : 10 ^ 9 ≤ n) :
    10000 * Real.log (n + 4) * (Real.log (n + 4) + 0.35) *
      (Real.log (n + 4) - 5.7) ^ 2 < 0.99 * n := by
  let L := Real.log (n + 4)
  let t := Real.log ((n + 4) / 1000000004)
  let z := 1 + t / 4
  have hn' : 1000000000 ≤ n := by norm_num at hn; exact hn
  have hp : 0 < n + 4 := by linarith
  have ht : 0 ≤ t := Real.log_nonneg ((le_div_iff₀ (by norm_num)).mpr (by linarith))
  have hz : 0 < z := by dsimp [z]; linarith
  have hL0 : 0 ≤ L := Real.log_nonneg (by linarith)
  have hL : L ≤ 20.724 + t := by
    dsimp [L, t]
    rw [Real.log_div hp.ne' (by norm_num)]
    linarith [log_base_le]
  have h1 : L ≤ 20.724 * z := by dsimp [z]; linarith
  have h2 : L + 0.35 ≤ 21.074 * z := by dsimp [z]; linarith
  have h3 : (L - 5.7) ^ 2 ≤ (15.024 * z) ^ 2 := by
    apply sq_le_sq' <;> dsimp [z] <;> linarith
  have hz4 : z ^ 4 ≤ (n + 4) / 1000000004 := by
    calc
      z ^ 4 ≤ Real.exp (t / 4) ^ 4 := by
        apply pow_le_pow_left₀ hz.le
        dsimp [z]
        linarith [Real.add_one_le_exp (t / 4)]
      _ = Real.exp t := by rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      _ = _ := Real.exp_log (div_pos hp (by norm_num))
  change 10000 * L * (L + 0.35) * (L - 5.7) ^ 2 < _
  calc
    _ ≤ 10000 * (20.724 * z) * (21.074 * z) * (15.024 * z) ^ 2 :=
      mul_le_mul (mul_le_mul (mul_le_mul_of_nonneg_left h1 (by norm_num)) h2
        (by linarith) (by positivity)) h3 (sq_nonneg _) (by positivity)
    _ = (10000 * 20.724 * 21.074 * 15.024 ^ 2) * z ^ 4 := by ring
    _ < 990000000 * z ^ 4 := mul_lt_mul_of_pos_right (by norm_num) (pow_pos hz _)
    _ ≤ 990000000 * ((n + 4) / 1000000004) := by gcongr
    _ ≤ 0.99 * n := by linarith

end Brocard.Analytic
