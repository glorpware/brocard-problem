import Brocard.Geometry.UniformPowerGap
import Brocard.Generalized.FactorialNotPower
import Mathlib.Analysis.SpecificLimits.Basic

/-!
Claim E1.4. For each fixed integer k ≥ 2, let d_k(n) be the distance from n! to the nearest
positive integer kth power. Assuming abc, log d_k(n) / log(n!) tends to 1 − 1/k.
-/

namespace Brocard

open Filter
open scoped Topology

/-- The minimum distance from n! to a kth power with positive integer base. -/
noncomputable def nearestPowerGap (n k : ℕ) : ℕ :=
  sInf {d : ℕ | ∃ m : ℕ, 0 < m ∧ Nat.dist n.factorial (m ^ k) = d}

theorem nearestPowerGap_attained (n k : ℕ) :
    ∃ m : ℕ, 0 < m ∧ Nat.dist n.factorial (m ^ k) = nearestPowerGap n k :=
  Nat.sInf_mem (s := {d : ℕ | ∃ m : ℕ, 0 < m ∧ Nat.dist n.factorial (m ^ k) = d})
    ⟨_, 1, Nat.zero_lt_one, rfl⟩

theorem nearestPowerGap_le (n k m : ℕ) (hm : 0 < m) :
    nearestPowerGap n k ≤ Nat.dist n.factorial (m ^ k) :=
  Nat.sInf_le (s := {d : ℕ | ∃ m : ℕ, 0 < m ∧ Nat.dist n.factorial (m ^ k) = d})
    ⟨m, hm, rfl⟩

/-- Rounding the positive real kth root down gives an unconditional upper bound. -/
theorem nearestPowerGap_upper (n : ℕ) {k : ℕ} (hk : 2 ≤ k) :
    (nearestPowerGap n k : ℝ) ≤ (k : ℝ) * (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ)) := by
  let x : ℝ := (n.factorial : ℝ) ^ (1 / (k : ℝ))
  let r : ℕ := ⌊x⌋₊
  have hF : 1 ≤ (n.factorial : ℝ) := by exact_mod_cast Nat.factorial_pos n
  have hk' : (0 : ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  have hx : 1 ≤ x := Real.one_le_rpow hF (by positivity)
  have hr : 0 < r := (Nat.one_le_floor_iff x).mpr hx
  have hle : (r : ℝ) ≤ x := Nat.floor_le (by linarith)
  have hlt : x < (r : ℝ) + 1 := Nat.lt_floor_add_one x
  have hpow : x ^ k = (n.factorial : ℝ) := by
    dsimp [x]
    rw [← Real.rpow_mul_natCast (by positivity), one_div_mul_cancel hk'.ne', Real.rpow_one]
  have hmono : (r : ℝ) ^ k ≤ x ^ k := pow_le_pow_left₀ (by positivity) hle _
  have hrF : r ^ k ≤ n.factorial := by rw [hpow] at hmono; exact_mod_cast hmono
  have hdist : (Nat.dist n.factorial (r ^ k) : ℝ) = |x ^ k - (r : ℝ) ^ k| := by
    rw [Nat.dist_eq_sub_of_le_right hrF, Nat.cast_sub hrF, Nat.cast_pow,
      abs_of_nonneg (sub_nonneg.mpr hmono), hpow]
  have hstep := abs_pow_sub_pow_le x (r : ℝ) k
  simp only [abs_of_nonneg (sub_nonneg.mpr hle), abs_of_nonneg (by linarith : 0 ≤ x),
    abs_of_nonneg (Nat.cast_nonneg r : 0 ≤ (r : ℝ)), max_eq_left hle] at hstep
  have hderiv : x ^ (k - 1) = (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ)) := by
    dsimp [x]
    rw [← Real.rpow_mul_natCast (by positivity)]
    congr 1
    rw [Nat.cast_sub (by omega : 1 ≤ k), Nat.cast_one]
    field_simp
  calc
    (nearestPowerGap n k : ℝ) ≤ (Nat.dist n.factorial (r ^ k) : ℝ) := by
      exact_mod_cast nearestPowerGap_le n k r hr
    _ ≤ ((x - (r : ℝ)) * (k : ℝ)) * x ^ (k - 1) := hdist ▸ hstep
    _ ≤ (1 * (k : ℝ)) * x ^ (k - 1) := by gcongr; linarith
    _ = _ := by rw [one_mul, hderiv]

/-- For each fixed integer k ≥ 2, let d_k(n) be the distance from n! to the nearest
positive integer kth power. Assuming abc, log d_k(n) / log(n!) tends to 1 − 1/k. -/
theorem tendsto_log_nearestPowerGap_of_abc
    (habc : AbcBound)
    {k : ℕ} (hk : 2 ≤ k) :
    Tendsto (fun n : ℕ ↦ Real.log (nearestPowerGap n k : ℝ) / Real.log (n.factorial : ℝ))
      atTop (𝓝 (1 - 1 / (k : ℝ))) := by
  let a : ℝ := 1 - 1 / (k : ℝ)
  have hlog : Tendsto (fun n : ℕ ↦ Real.log (n.factorial : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop.comp factorial_tendsto_atTop)
  have hk' : (0 : ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  have hpos (n : ℕ) (hn : 2 ≤ n) : 0 < (nearestPowerGap n k : ℝ) := by
    obtain ⟨m, _, hm⟩ := nearestPowerGap_attained n k
    have hne := GeneralPower.factorial_ne_power (m := m) hn hk
    exact_mod_cast (Nat.pos_of_ne_zero (fun h ↦ hne (Nat.eq_of_dist_eq_zero (hm.trans h))))
  apply tendsto_order.mpr
  constructor
  · intro b hb
    change b < a at hb
    let η := (a - b) / 2
    have hη : 0 < η := by dsimp [η]; linarith
    filter_upwards [eventually_factorial_power_gap_of_abc habc hη, hlog.eventually_gt_atTop 0]
      with n hn hL
    obtain ⟨m, hm, hmin⟩ := nearestPowerGap_attained n k
    have hlow := hn m k hm hk
    rw [hmin] at hlow
    have hF : (0 : ℝ) < n.factorial := by exact_mod_cast Nat.factorial_pos n
    have h := Real.log_le_log (Real.rpow_pos_of_pos hF _) hlow
    rw [Real.log_rpow hF] at h
    change (a - η) * Real.log (n.factorial : ℝ) ≤ _ at h
    apply (lt_div_iff₀ hL).mpr
    exact (mul_lt_mul_of_pos_right (by dsimp [η]; linarith : b < a - η) hL).trans_le h
  · intro b hb
    change a < b at hb
    filter_upwards [eventually_ge_atTop 2, hlog.eventually_gt_atTop 0,
      hlog.eventually_gt_atTop (Real.log (k : ℝ) / (b - a))] with n hn hL hthreshold
    have hF : (0 : ℝ) < n.factorial := by exact_mod_cast Nat.factorial_pos n
    have hu := Real.log_le_log (hpos n hn) (nearestPowerGap_upper n hk)
    rw [Real.log_mul hk'.ne' (Real.rpow_pos_of_pos hF _).ne', Real.log_rpow hF] at hu
    change _ ≤ Real.log (k : ℝ) + a * Real.log (n.factorial : ℝ) at hu
    have herr := (div_lt_iff₀ (sub_pos.mpr hb)).mp hthreshold
    apply (div_lt_iff₀ hL).mpr
    nlinarith

end Brocard
