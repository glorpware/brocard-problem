import Brocard.Modular.ExternalSquareDepth
import Brocard.Modular.WilsonDigits

/-!
Claim U1.5. If testing an external prime beyond depth one first
reveals a nonsquare, its nonempty complementary tail has length
at least the least positive k satisfying k! ≥ n+k. This threshold is
asymptotic to log n / log log n, with an extra two in the even case.
-/

namespace Brocard.PrimeJets

open Filter Real
open scoped Topology

variable {n k p : ℕ}

private theorem double_le_factorial (hn : 3 ≤ n) : n + n ≤ n.factorial := by
  have hh : 2 ≤ (n-1).factorial :=
    (Nat.one_lt_factorial.mpr (by omega : 1 < n - 1))
  rw [← Nat.mul_factorial_pred (by omega : n ≠ 0), ← mul_two]
  exact Nat.mul_le_mul_left n hh

private theorem threshold_exists (n : ℕ) : ∃ k : ℕ, 0 < k ∧ n + k ≤ k.factorial :=
  ⟨n+3, by omega, (by omega : n + (n+3) ≤ n+3 + (n+3)).trans
    (double_le_factorial (by omega))⟩

/-- The non-Wilson threshold, independent of prime gaps. -/
def tailThreshold (n : ℕ) : ℕ := Nat.find (threshold_exists n)

theorem tailThreshold_spec (n : ℕ) :
    0 < tailThreshold n ∧ n + tailThreshold n ≤ (tailThreshold n).factorial :=
  Nat.find_spec (threshold_exists n)

theorem tailThreshold_le (hk : 0 < k) (hle : n + k ≤ k.factorial) : tailThreshold n ≤ k :=
  Nat.find_min' (threshold_exists n) ⟨hk, hle⟩

theorem tailThreshold_atTop : Tendsto tailThreshold atTop atTop := by
  refine tendsto_atTop.2 (fun t => ?_)
  filter_upwards [eventually_gt_atTop t.factorial] with n hn
  by_contra! h
  have h₁ := Nat.factorial_le h.le
  have h₂ := (tailThreshold_spec n).2
  omega

/-- Minimality confines the factorial to a multiplicative factor 2k of n. -/
theorem threshold_sandwich (hn : 3 ≤ n) (hk : k = tailThreshold n) :
    2 ≤ k ∧ n ≤ k.factorial ∧ k.factorial ≤ (2 * k) * n := by
  have hl := tailThreshold_spec n
  have hkn := tailThreshold_le (by omega : 0 < n) (double_le_factorial hn)
  rw [← hk] at hl hkn
  have hk2 : 2 ≤ k := by
    by_contra! h
    have := Nat.factorial_eq_one.mpr (show k ≤ 1 by omega)
    omega
  have hprev : (k-1).factorial < n + (k-1) := by
    by_contra! h
    have := tailThreshold_le (by omega : 0 < k-1) h
    omega
  refine ⟨hk2, by omega, ?_⟩
  rw [← Nat.mul_factorial_pred (by omega : k ≠ 0), mul_comm 2 k, mul_assoc]
  exact Nat.mul_le_mul_left k (by omega)

/-- A form of Stirling inversion with an explicit one-sided error. -/
theorem threshold_log (hn : 3 ≤ n) (hk : k = tailThreshold n) :
    1 - 3 / log k ≤ log n / (k * log k) ∧ log n / (k * log k) ≤ 1 := by
  obtain ⟨hk2, hl, hu⟩ := threshold_sandwich hn hk
  have hk' : (1 : ℝ) < k := by exact_mod_cast (show 1 < k by omega)
  have hk0 : (0 : ℝ) < k := by linarith
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hlog := Real.log_pos hk'
  have hmul := mul_pos hk0 hlog
  constructor
  · have hv := Stirling.le_log_factorial_stirling (by omega : k ≠ 0)
    have hπ := Real.log_nonneg (show (1 : ℝ) ≤ 2 * Real.pi by linarith [Real.pi_gt_three])
    have hupper := Real.log_le_log (by positivity : 0 < (k.factorial : ℝ))
      (show (k.factorial : ℝ) ≤ (2 * k) * n by exact_mod_cast hu)
    rw [Real.log_mul (by positivity) hn0.ne'] at hupper
    have h2 := Real.log_le_sub_one_of_pos (by positivity : 0 < (2 : ℝ) * k)
    rw [le_div_iff₀ hmul, sub_mul, one_mul, ← mul_assoc, mul_right_comm (3 / log k),
      div_mul_cancel₀ _ hlog.ne']
    linarith
  · rw [div_le_iff₀ hmul, one_mul, ← Real.log_pow]
    exact Real.log_le_log hn0 (by exact_mod_cast hl.trans (Nat.factorial_le_pow k))

/-- Invert the leading term k log k by taking a second logarithm.
The logarithm of the relative error tends to zero. -/
theorem threshold_asymptotic :
    Tendsto (fun n : ℕ => (tailThreshold n : ℝ) / (log n / log (log n))) atTop (𝓝 1) := by
  let k := fun n => (tailThreshold n : ℝ)
  let t := fun n : ℕ => log n / (k n * log (k n))
  have hk : Tendsto k atTop atTop := tendsto_natCast_atTop_atTop.comp tailThreshold_atTop
  have hl : Tendsto (fun n => log (k n)) atTop atTop := Real.tendsto_log_atTop.comp hk
  have ht : Tendsto t atTop (𝓝 1) := by
    have hh : Tendsto (fun n => 1 - 3 / log (k n)) atTop (𝓝 1) := by
      simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub
        ((tendsto_const_nhds (x := (3 : ℝ))).div_atTop hl)
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hh tendsto_const_nhds
    · filter_upwards [eventually_ge_atTop 3] with n hn
      exact (threshold_log hn rfl).1
    · filter_upwards [eventually_ge_atTop 3] with n hn
      exact (threshold_log hn rfl).2
  have htl : Tendsto (fun n => log (t n) / log (k n)) atTop (𝓝 0) :=
    (ht.log (by norm_num)).div_atTop hl
  have hll : Tendsto (fun n => log (log (k n)) / log (k n)) atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp hl
  have hh : Tendsto (fun n : ℕ => log (log n) / log (k n)) atTop (𝓝 1) := by
    have hlim := (htl.add hll).add (tendsto_const_nhds (x := (1 : ℝ)))
    rw [zero_add, zero_add] at hlim
    apply hlim.congr'
    filter_upwards [hk.eventually_gt_atTop 1, eventually_gt_atTop 1] with n hk1 hn
    have h0 := Real.log_pos hk1
    have hn0 := Real.log_pos (by exact_mod_cast hn : 1 < (n : ℝ))
    have hx : 0 < k n := by linarith
    simp only [t, Real.log_div hn0.ne' (mul_pos hx h0).ne', Real.log_mul hx.ne' h0.ne']
    field_simp
    ring
  have he := hh.div ht (by norm_num)
  rw [div_one] at he
  apply he.congr'
  filter_upwards [hk.eventually_gt_atTop 1] with n hk1
  have h0 := Real.log_pos hk1
  have hx : 0 < k n := by linarith
  change log (log n) / log (k n) / (log n / (k n * log (k n))) =
    k n / (log n / log (log n))
  simp only [div_eq_mul_inv, mul_inv_rev, inv_inv]
  field_simp

/-- Odd and even tail lengths force divisibility of different
nonzero integers, which accounts for the two-unit difference. -/
theorem singular_tail_size (hp : p.Prime) (hsize : n + k + 1 = p)
    (hk : 0 < k) (hs : p ∣ n.factorial + 1) :
    (Odd k → n + k ≤ k.factorial) ∧ (Even k → n + k + 2 ≤ k.factorial) := by
  constructor
  · intro ho
    have := Nat.le_of_dvd (by omega) ((odd_reflection hp hsize ho).mp hs)
    omega
  · intro he
    have hk2 : 1 < k := by obtain ⟨t, ht⟩ := he; omega
    have hpos := Nat.one_lt_factorial.mpr hk2
    have hh := (singular_iff hp hsize).mp hs
    rw [signedFactorial, he.neg_one_pow, one_mul, ← Nat.cast_one (R := ℤ),
      ← Nat.cast_sub (by omega : 1 ≤ k.factorial), Int.natCast_dvd_natCast] at hh
    have := Nat.le_of_dvd (by omega) hh
    omega

theorem minimum_new_tail :
    (∀ n k p : ℕ, 4 ≤ n → p.Prime → n + k + 1 = p → 0 < k →
      IsSquare ((n.factorial + 1 : ℕ) : ZMod p) →
      (∃ j : ℕ, ¬ IsSquare ((n.factorial + 1 : ℕ) : ZMod (p ^ j))) →
      tailThreshold n ≤ k ∧ (Odd k → n + k ≤ k.factorial) ∧
        (Even k → n + k + 2 ≤ k.factorial)) ∧
    Tendsto (fun n : ℕ => (tailThreshold n : ℝ) / (log n / log (log n))) atTop (𝓝 1) := by
  refine ⟨?_, threshold_asymptotic⟩
  rintro n k p hn hp hsize hk ht ⟨j,hj⟩
  letI : Fact p.Prime := ⟨hp⟩
  have hs : p ∣ n.factorial + 1 := by
    by_contra h
    exact hj (LocalSquares.square_at_power
      (LocalSquares.lift_unit_square (by omega : p ≠ 2) h ht) j)
  have hh := singular_tail_size hp hsize hk hs
  refine ⟨tailThreshold_le hk ?_, hh⟩
  rcases Nat.even_or_odd k with he | ho
  · have := hh.2 he; omega
  exact hh.1 ho

end Brocard.PrimeJets
