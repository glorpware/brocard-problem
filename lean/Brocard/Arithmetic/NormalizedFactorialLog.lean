import Mathlib

/-!
Claim A8.39: if n! = 4N and n >= 2, log N >= n(log n - 2).
Draft, not built or audited.
-/

namespace Brocard.OddCapacity

theorem normalized_factorial_log_lower {n N : ℕ} (hn : 2 ≤ n)
    (hF : n.factorial = 4 * N) :
    (n : ℝ) * (Real.log (n : ℝ) - 2) ≤ Real.log (N : ℝ) := by
  have hf (k : ℕ) : (k : ℝ) * (Real.log (k : ℝ) - 1) ≤
      Real.log (k.factorial : ℝ) := by
    induction k with
    | zero => norm_num
    | succ k ih =>
      by_cases hk : k = 0
      · subst k
        norm_num [Nat.factorial]
      · have hkR : 0 < (k : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hk
        have hp : 0 < (k : ℝ) + 1 := by positivity
        have hl := Real.log_le_sub_one_of_pos (div_pos hp hkR)
        rw [Real.log_div hp.ne' hkR.ne'] at hl
        have heq : ((k : ℝ) + 1) / (k : ℝ) - 1 = 1 / (k : ℝ) := by
          field_simp [hkR.ne'] <;> ring
        rw [heq] at hl
        have hmul := (le_div_iff₀ hkR).mp hl
        have hfac : (k.factorial : ℝ) ≠ 0 := by
          exact_mod_cast Nat.factorial_ne_zero k
        rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ,
          Real.log_mul hp.ne' hfac]
        nlinarith only [ih, hmul]
  have hN0 : N ≠ 0 := by
    intro h
    rw [h, mul_zero] at hF
    exact Nat.factorial_ne_zero n hF
  have hNR : (N : ℝ) ≠ 0 := by exact_mod_cast hN0
  have h := hf n
  rw [hF, Nat.cast_mul, Real.log_mul (by norm_num : (↑(4 : ℕ) : ℝ) ≠ 0) hNR] at h
  norm_num at h
  have h4 : Real.log (4 : ℝ) ≤ 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
    linarith [Real.log_two_lt_d9]
  have hnR : (2 : ℝ) ≤ n := by exact_mod_cast hn
  nlinarith only [h, h4, hnR]

end Brocard.OddCapacity
