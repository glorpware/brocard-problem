import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

/-! Claim C5.11. The logarithmic factor in the 7-adic estimate for adjacent factorial
squares is less than 0.93 times the square root of the index for every real index
at least ten to the fifteenth power. -/

namespace Brocard.Analytic

private theorem log_cutoff_bounds :
    34.3 ≤ Real.log ((10 : ℝ) ^ 15) ∧ Real.log ((10 : ℝ) ^ 15) ≤ 34.539 := by
  constructor
  · have h := Real.log_le_log (by positivity : 0 < (2 : ℝ) ^ 99)
        (by norm_num : (2 : ℝ) ^ 99 ≤ (10 ^ 15) ^ 2)
    rw [Real.log_pow, Real.log_pow] at h
    push_cast at h
    change 99 * Real.log 2 ≤ 2 * Real.log ((10 : ℝ) ^ 15) at h
    calc
      (34.3 : ℝ) ≤ 99 * 0.6931471803 / 2 := by norm_num
      _ ≤ 99 * Real.log 2 / 2 := by gcongr; exact Real.log_two_gt_d9.le
      _ ≤ _ := (div_le_iff₀ (by norm_num)).mpr (by rwa [mul_comm _ 2])
  · have hs : (10 : ℝ) ≤
        ∑ i ∈ Finset.range 15, (2.3026 : ℝ) ^ i / i.factorial := by
      norm_num [Finset.sum_range_succ, Nat.factorial]
    have he := hs.trans (Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 2.3026) 15)
    rw [Real.log_pow]
    linarith [(Real.log_le_iff_le_exp (by norm_num : (0 : ℝ) < 10)).mpr he]

private theorem log_correction_bounds {L : ℝ} (hL : 34.3 ≤ L) :
    0.44 ≤ Real.log L - Real.log (6 / 0.272) ∧
      Real.log L - Real.log (6 / 0.272) ≤ L / 2 := by
  have hp : 0 < L := by linarith
  constructor
  · rw [← Real.log_div hp.ne' (by norm_num)]
    apply (Real.le_log_iff_exp_le (by positivity)).mpr
    have he := Real.exp_bound' (by norm_num : (0 : ℝ) ≤ 0.44)
      (by norm_num : (0.44 : ℝ) ≤ 1) (by decide : 0 < 5)
    norm_num [Finset.sum_range_succ, Nat.factorial] at he
    linarith
  · have h := Real.log_le_sub_one_of_pos (div_pos hp (by norm_num : (0 : ℝ) < 2))
    rw [Real.log_div hp.ne' (by norm_num)] at h
    linarith [Real.log_two_lt_d9, Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 6 / 0.272)]

/-- For every real index at least ten to the fifteenth power, the logarithmic
factor in the 7-adic adjacent-factorial estimate is less than 0.93 times its square root. -/
theorem adjacent_seven_log_margin {n : ℝ} (hn : 10 ^ 15 ≤ n) :
    87.04 * (Real.log n) ^ 2 *
      (Real.log n / 2 - Real.log (Real.log n) + Real.log (6 / 0.272)) ^ 2 <
      0.93 * Real.sqrt n := by
  let L := Real.log n
  let t := Real.log (n / 10 ^ 15)
  let z := 1 + t / 8
  have hp : 0 < n := lt_of_lt_of_le (by norm_num) hn
  have ht : 0 ≤ t := Real.log_nonneg ((le_div_iff₀ (by norm_num)).mpr (by simpa using hn))
  have hz : 0 < z := by dsimp [z]; linarith
  have hbase := log_cutoff_bounds
  have hL : 34.3 ≤ L := hbase.1.trans (Real.log_le_log (by norm_num) hn)
  have hupper : L ≤ 34.539 + t := by
    dsimp [L, t]
    rw [Real.log_div hp.ne' (by norm_num)]
    linarith [hbase.2]
  obtain ⟨hc, hd⟩ := log_correction_bounds hL
  have h₁ : L ^ 2 ≤ (34.539 * z) ^ 2 := by
    apply sq_le_sq' <;> dsimp [z] <;> linarith
  have h₂ : (L / 2 - Real.log L + Real.log (6 / 0.272)) ^ 2 ≤
      (16.8295 * z) ^ 2 := by
    apply sq_le_sq' <;> dsimp [z] <;> linarith
  have hz8 : z ^ 8 ≤ n / 10 ^ 15 := by
    calc
      z ^ 8 ≤ Real.exp (t / 8) ^ 8 := by
        apply pow_le_pow_left₀ hz.le
        dsimp [z]
        linarith [Real.add_one_le_exp (t / 8)]
      _ = Real.exp t := by rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      _ = _ := Real.exp_log (div_pos hp (by norm_num))
  have hsqrt : 31622776 * z ^ 4 ≤ Real.sqrt n := by
    apply Real.le_sqrt_of_sq_le
    calc
      (31622776 * z ^ 4) ^ 2 ≤ 10 ^ 15 * z ^ 8 := by
        rw [mul_pow, ← pow_mul]
        exact mul_le_mul_of_nonneg_right (by norm_num) (by positivity)
      _ ≤ n := by linarith
  change 87.04 * L ^ 2 * _ < _
  calc
    _ ≤ 87.04 * (34.539 * z) ^ 2 * (16.8295 * z) ^ 2 := by gcongr
    _ = (87.04 * 34.539 ^ 2 * 16.8295 ^ 2) * z ^ 4 := by ring
    _ < (0.93 * 31622776) * z ^ 4 :=
      mul_lt_mul_of_pos_right (by norm_num) (pow_pos hz _)
    _ ≤ 0.93 * Real.sqrt n := by linarith

end Brocard.Analytic
