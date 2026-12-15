-- --- Imports --- --

import drafts.ConditionalHeight.Weights
import drafts.ConditionalHeight.LogBounds

/-!
Claim E8.7. For n at least 100000, the logarithm of n!/4 exceeds the factorial
majorant by more than 72 + 109n/4320.

Uncompiled draft of §4. The proof uses the tangent bound for log twice at each
integer step. This avoids integrating a floor function. Decimals are exact rationals.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open Real

-- --- Tangent estimates for the factorial --- --

----------------------------------------------------------------
/-- Main term in the logarithm of a factorial. -/
private def G (x : ℝ) : ℝ := x * log x - x

----------------------------------------------------------------
/-- Bound an increment from below by the tangent at its left endpoint. -/
private theorem tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    (y - x) * log x ≤ G y - G x := by
  have h := log_le_sub_one_of_pos (div_pos hx hy)
  rw [log_div hx.ne' hy.ne'] at h
  have h' := (le_div_iff₀ hy).mp (show log x - log y + 1 ≤ x / y by linarith)
  unfold G
  linarith only [h']

----------------------------------------------------------------
/-- Apply the tangent in both directions on a unit interval. -/
private theorem step_bounds {m : ℕ} (hm : 1 ≤ m) :
    log m ≤ G ((m : ℝ) + 1) - G m ∧ G ((m : ℝ) + 1) - G m ≤ log ((m : ℝ) + 1) := by
  have h : 0 < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
  have h' : 0 < (m : ℝ) + 1 := by positivity
  constructor
  · linarith only [tangent h h']
  · linarith only [tangent h' h]

----------------------------------------------------------------
/-- Telescope the two bounds, starting at one factorial. -/
private theorem factorial_bounds {m : ℕ} (hm : 1 ≤ m) :
    G m + 1 ≤ F m ∧ F m ≤ G m + 1 + log m := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases h : m = 0
    · subst m
      norm_num [G, F]
    have hm' : 1 ≤ m := Nat.pos_of_ne_zero h
    obtain ⟨hl, hu⟩ := ih hm'
    obtain ⟨ha, hb⟩ := step_bounds hm'
    have hF : F (m + 1) = log ((m : ℝ) + 1) + F m := by
      unfold F
      rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one,
        log_mul (by positivity) (by exact_mod_cast Nat.factorial_ne_zero m)]
    rw [hF, Nat.cast_succ]
    constructor <;> linarith

----------------------------------------------------------------
/-- Changing the real argument to its integer part costs at most log n. -/
private theorem floor_bounds {n d : ℕ} (hd : 1 ≤ d) (hdn : d ≤ n) :
    |F (n / d) - G ((n : ℝ) / d)| ≤ 1 + log n := by
  let m := n / d
  let x := (n : ℝ) / d
  have hm : 1 ≤ m := (Nat.le_div_iff_mul_le hd).mpr (by simpa using hdn)
  have hm' : 1 ≤ (m : ℝ) := by exact_mod_cast hm
  have hd' : 1 ≤ (d : ℝ) := by exact_mod_cast hd
  have hd₀ : 0 < (d : ℝ) := by linarith
  have hmx : (m : ℝ) ≤ x := by
    apply (le_div_iff₀ hd₀).mpr
    exact_mod_cast Nat.div_mul_le_self n d
  have hxm : x < (m : ℝ) + 1 := by
    apply (div_lt_iff₀ hd₀).mpr
    exact_mod_cast (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (n / d))
  have hxn : x ≤ (n : ℝ) := div_le_self (Nat.cast_nonneg _) hd'
  have hm₀ : 0 < (m : ℝ) := by linarith
  have hx₀ := hm₀.trans_le hmx
  have hlm := log_nonneg hm'
  have hlx := log_nonneg (hm'.trans hmx)
  have hln := log_le_log hx₀ hxn
  have hlm' := log_le_log hm₀ hmx
  have hlo : G m ≤ G x := by
    linarith only [tangent hm₀ hx₀, mul_nonneg (sub_nonneg.mpr hmx) hlm]
  have hhi : G x - G m ≤ log x := by
    have hle := mul_le_of_le_one_left hlx (by linarith : x - m ≤ 1)
    linarith only [tangent hx₀ hm₀, hle]
  change |F m - G x| ≤ 1 + log n
  obtain ⟨hl, hu⟩ := factorial_bounds hm
  exact abs_le.mpr ⟨by linarith only [hl, hhi, hln], by linarith only [hu, hlo, hlm', hln]⟩

-- --- The linear term in Q --- --

----------------------------------------------------------------
/-- The surviving linear coefficient in Q. -/
private def C : ℝ := 7 / 15 * log 2 + 3 / 10 * log 3 + 1 / 6 * log 5

----------------------------------------------------------------
/-- Use the three elementary logarithm intervals. -/
private theorem C_bounds : 0 < C ∧ C < 0.925 := by
  unfold C
  constructor <;> linarith only [log_two_gt_d9, log_two_lt_d9, log_three_bounds.1,
    log_three_bounds.2, log_five_bounds.1, log_five_bounds.2]

----------------------------------------------------------------
/-- The five main terms reduce to a single linear term. -/
private theorem cancel_main {x : ℝ} (hx : 0 < x) :
    G x - G (x / 2) - G (x / 3) - G (x / 5) + G (x / 30) = C * x := by
  have h : log 30 = log 2 + log 3 + log 5 := by
    rw [show (30 : ℝ) = 2 * 3 * 5 by norm_num, log_mul (by norm_num) (by norm_num),
      log_mul (by norm_num) (by norm_num)]
  unfold G C
  rw [log_div hx.ne' (by norm_num), log_div hx.ne' (by norm_num),
    log_div hx.ne' (by norm_num), log_div hx.ne' (by norm_num), h]
  ring

----------------------------------------------------------------
/-- Apply the error estimate to all five factorials at one scale. -/
private theorem Q_bounds {n d : ℕ} (hd : 1 ≤ d) (h : 30 * d ≤ n) :
    -(5 * (1 + log n)) ≤ Q (n / d) - C * ((n : ℝ) / d) ∧
    Q (n / d) - C * ((n : ℝ) / d) ≤ 5 * (1 + log n) := by
  have hx : 0 < (n : ℝ) / d := by
    have hn : 0 < n := by omega
    have hd' : 0 < d := by omega
    positivity
  have hu (b : ℕ) (hb : 1 ≤ b) (hb' : b ≤ 30) :=
    abs_le.mp (floor_bounds (n := n) (d := d * b) (Nat.mul_pos hd hb)
      ((Nat.mul_le_mul_left d hb').trans (by rwa [Nat.mul_comm])))
  have a := abs_le.mp (floor_bounds (n := n) hd (by omega))
  have b := hu 2 (by decide) (by decide)
  have c := hu 3 (by decide) (by decide)
  have e := hu 5 (by decide) (by decide)
  have t := hu 30 (by decide) (by decide)
  simp only [Nat.cast_mul, Nat.cast_ofNat, ← div_div] at b c e t
  rw [← cancel_main hx, Q]
  simp only [Nat.div_div_eq_div_mul]
  constructor
  · linarith only [a.1, b.2, c.2, e.2, t.1]
  · linarith only [a.2, b.1, c.1, e.1, t.2]

-- --- Uniform comparison at the cutoff --- --

----------------------------------------------------------------
/-- The negative coefficient requires the lower bound at d = 2. -/
private theorem majorant_upper {n : ℕ} (hn : 100000 ≤ n) :
    majorant n < 10.36 * n + 295 * (1 + log n) + 11 / 7776 * F n := by
  have h₀ := (Q_bounds (n := n) (d := 1) (by decide) (by omega)).2
  have h₁ := (Q_bounds (n := n) (d := 6) (by decide) (by omega)).2
  have h₂ := (Q_bounds (n := n) (d := 36) (by decide) (by omega)).2
  have h₃ := (Q_bounds (n := n) (d := 216) (by decide) (by omega)).2
  have h₄ := (Q_bounds (n := n) (d := 1296) (by decide) (by omega)).2
  have hhalf := (Q_bounds (n := n) (d := 2) (by decide) (by omega)).1
  simp only [Nat.div_one, Nat.cast_one, div_one, Nat.cast_ofNat] at h₀ h₁ h₂ h₃ h₄ hhalf
  have hn' : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hC := mul_lt_mul_of_pos_right C_bounds.2 hn'
  unfold majorant
  linarith only [h₀, h₁, h₂, h₃, h₄, hhalf, hC, hn']

----------------------------------------------------------------
/-- Compare the linear bounds with the logarithm of the quarter factorial. -/
theorem majorant_gap {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    majorant n + 72 + 109 / 4320 * n < log N := by
  have hn' : (100000 : ℝ) ≤ n := by exact_mod_cast hn
  have hn₀ : (0 : ℝ) < n := by linarith
  have hN : 0 < N := (large_exponents hn hF).1
  have hf : F n = 2 * log 2 + log N := by
    rw [F, hF, Nat.cast_mul, Nat.cast_ofNat, log_mul (by norm_num) (by positivity),
      show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow, Nat.cast_ofNat]
  have hlo : 11.45 < log n := log_cutoff.1.trans_le (log_le_log (by norm_num) hn')
  have hl : 10.44 * n < log N := by
    have hb := (factorial_bounds (m := n) (by omega)).1
    unfold G at hb
    linarith only [hf, hb, hn', log_two_lt_d9, mul_lt_mul_of_pos_left hlo hn₀]
  have hlog : 1 + log n ≤ 13 * n / 100000 := by
    have h := log_le_sub_one_of_pos (by positivity : 0 < (n : ℝ) / 100000)
    rw [log_div hn₀.ne' (by norm_num)] at h
    linarith only [h, log_cutoff.2, hn']
  have hu : majorant n + 72 < 10.40 * n + 11 / 7776 * log N := by
    linarith only [majorant_upper hn, hlog, hf, log_two_lt_d9, hn']
  linarith only [hl, hu]

----------------------------------------------------------------
/-- The positive margin is independent of all height assumptions. -/
theorem factorial_gap {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    cost N + 72 + 109 / 4320 * n < log N := by
  have h := cost_le_majorant hn hF
  linarith only [h, majorant_gap hn hF]

end Brocard.Draft.ConditionalHeight
