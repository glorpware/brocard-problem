import Brocard.Arithmetic.KernelSize
import Brocard.Arithmetic.PellGrowth

/-!
Claim A6.2. Uniform bound on the power index whenever a positive Pell
unit raised to that power has the factorial coefficient. Neither a
choice of generator across n nor an infinite family of hits is needed.
-/

namespace Brocard.Kernel

open Filter Pell
open scoped Topology

variable {n d k : ℕ}

/-- Upper integral comparison by a discrete telescoping inequality. -/
theorem log_factorial_upper (hn : 1 ≤ n) :
    Real.log (n.factorial : ℝ) ≤ n * (Real.log n - 1) + Real.log n + 1 := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    have h := Real.log_le_sub_one_of_pos
      (by positivity : (0 : ℝ) < n / ((n : ℝ)+1))
    rw [Real.log_div hn'.ne' (by positivity)] at h
    have h' := (le_div_iff₀ (by positivity : 0 < (n : ℝ)+1)).mp
      (show Real.log n - Real.log (n+1) + 1 ≤ (n : ℝ)/(n+1) by linarith only [h])
    have hf := Nat.factorial_pos n
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, Real.log_mul (by positivity) (by positivity)]
    linarith only [ih,h']

theorem index_power (u : Solution₁ (d : ℤ)) (hx : 0 < u.x) (hy : 0 < u.y)
    (he : (n.factorial : ℤ) = d * (u^k).y^2) : d^k ≤ n.factorial := by
  cases k with
  | zero => simpa using Nat.factorial_pos n
  | succ k =>
    have hl : (d : ℤ) ≤ u.x^2 := by
      rw [u.prop_x]
      have h1 : (1 : ℤ) ≤ u.y^2 := by nlinarith
      linarith [mul_le_mul_of_nonneg_left h1 (Int.natCast_nonneg d)]
    have hu : (d : ℤ) ^ (k+1) ≤ n.factorial := by
      rw [he,pow_succ']
      apply mul_le_mul_of_nonneg_left _ (Int.natCast_nonneg d)
      have hm := pow_le_pow_left₀ (Int.natCast_nonneg d) hl k
      rw [← pow_mul,mul_comm 2 k,pow_mul] at hm
      exact hm.trans (pow_le_pow_left₀ (by positivity) (pell_y_growth u hx hy k) 2)
    exact_mod_cast hu

/-- Separate the arithmetic estimates from the final division by
the kernel mass. Here r is √n, b is log 2 and l is log n. -/
private theorem solve_index {j n l b r : ℝ}
    (hj : 0 ≤ j) (hb : 1/2 ≤ b) (hl : 1 ≤ l) (hr : 32 ≤ r) (hs : r^2 = n)
    (h : j*(n*b-16*b*r) ≤ n*(l-1) + l + 1) :
    j ≤ (l-1)/b + 128*l/r := by
  have hb' : 0 < b := by linarith
  have hr' : 0 < r := by linarith
  have hn : 0 < n := hs ▸ sq_pos_of_pos hr'
  have ht : 16*b*r ≤ n*b/2 := by
    linarith only [congrArg (fun x : ℝ => x*b) hs,
      mul_nonneg (mul_nonneg hr'.le hb'.le) (sub_nonneg.mpr hr)]
  have hj' : j*b ≤ 3*l := by
    apply (mul_le_mul_iff_right₀ hn).mp
    have hg : 4 ≤ n := by nlinarith
    linarith [mul_le_mul_of_nonneg_right hg (by linarith : 0 ≤ l),
      mul_le_mul_of_nonneg_left ht hj]
  have hb'' : 64*l ≤ 128*l*b := by
    linarith [mul_le_mul_of_nonneg_left hb (by linarith : 0 ≤ l)]
  have hc : l + 1 ≤ 2*l*r := by nlinarith
  have hh : j*b*n ≤ (l-1)*n + 128*l*b*r := by
    linarith only [h,hc,mul_le_mul_of_nonneg_right hj' hr'.le,
      mul_le_mul_of_nonneg_right hb'' hr'.le,
      mul_nonneg (by linarith : 0 ≤ l) hr'.le]
  rw [← hs] at hh
  apply (mul_le_mul_iff_left₀ (show 0 < b*r^2 by positivity)).mp
  convert hh using 1 <;> field_simp

theorem pell_index_explicit (hn : 1024 ≤ n) (u : Solution₁ (sf n.factorial : ℤ))
    (hx : 0 < u.x) (hy : 0 < u.y)
    (he : (n.factorial : ℤ) = (sf n.factorial : ℤ) * (u^k).y^2) :
    (k : ℝ) ≤ (Real.log n - 1)/Real.log 2 + 128 * Real.log n / Real.sqrt n := by
  have hd := (decomposition (Nat.factorial_ne_zero n)).1.ne_zero
  have hd' := Nat.pos_of_ne_zero hd
  have hp := index_power u hx hy he
  have hg := Real.log_le_log (by positivity : (0 : ℝ) < (sf n.factorial : ℝ)^k)
    (show (sf n.factorial : ℝ)^k ≤ n.factorial by exact_mod_cast hp)
  rw [Real.log_pow] at hg
  have hr : (32 : ℝ) ≤ Real.sqrt n :=
    (Real.le_sqrt (by norm_num) (by positivity)).mpr (by norm_num; exact_mod_cast hn)
  have hl : 1 ≤ Real.log n := by
    have hh := Real.log_le_log (by norm_num : (0 : ℝ) < 2^2)
      (show (2 : ℝ)^2 ≤ n by exact_mod_cast (show 2^2 ≤ n by omega))
    rw [Real.log_pow] at hh
    norm_num at hh
    linarith [Real.log_two_gt_d9]
  apply solve_index (Nat.cast_nonneg k) (by linarith [Real.log_two_gt_d9]) hl hr
    (Real.sq_sqrt (Nat.cast_nonneg n))
  have hk := (abs_le.mp (kernel_log_error n)).1
  apply le_trans _ (hg.trans (log_factorial_upper (by omega)))
  exact mul_le_mul_of_nonneg_left (by linarith only [hk]) (Nat.cast_nonneg k)

theorem pell_index_bound :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
      ∀ (u : Solution₁ (sf n.factorial : ℤ)) (k : ℕ), 0 < u.x → 0 < u.y →
        (n.factorial : ℤ) = (sf n.factorial : ℤ) * (u^k).y^2 →
          (k : ℝ) ≤ (Real.log n - 1)/Real.log 2 + ε := by
  intro ε hε
  have h : Tendsto (fun n : ℕ => Real.log n / Real.sqrt n) atTop (𝓝 0) := by
    simp_rw [Real.sqrt_eq_rpow]
    exact (isLittleO_log_rpow_atTop (by norm_num : (0 : ℝ) < 1/2)).tendsto_div_nhds_zero.comp
      tendsto_natCast_atTop_atTop
  have ht : Tendsto (fun n : ℕ => 128 * Real.log n / Real.sqrt n) atTop (𝓝 0) := by
    simpa only [mul_zero,mul_div_assoc] using h.const_mul 128
  filter_upwards [eventually_ge_atTop (1024 : ℕ), ht.eventually (gt_mem_nhds hε)] with n hn he
  intro u k hx hy hf
  exact (pell_index_explicit hn u hx hy hf).trans (add_le_add_left he.le _)

end Brocard.Kernel
