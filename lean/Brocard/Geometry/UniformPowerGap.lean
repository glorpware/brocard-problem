import Brocard.Geometry.AbcPowerGap
import Brocard.Generalized.FactorialNotPower
import Mathlib.Order.Filter.AtTopBot.Floor

/-!
Claim E1.3. Assuming abc, for each positive real η there is a threshold after which the distance
from n! to every positive kth power is at least (n!)^(1 − 1/k − η). One threshold
works for every integer k ≥ 2.
-/

namespace Brocard

open Filter

private theorem eventually_constant_primorial_le_factorial_rpow
    {A δ : ℝ} (hA : 0 ≤ A) (hδ : 0 < δ) :
    ∀ᶠ n : ℕ in atTop, A * (primorial n : ℝ) ≤ (n.factorial : ℝ) ^ δ := by
  have hcancel (x : ℝ) (hx : 0 ≤ x) : (x ^ (1 / δ)) ^ δ = x := by
    rw [← Real.rpow_mul hx, one_div_mul_cancel hδ.ne', Real.rpow_one]
  filter_upwards [FloorSemiring.eventually_mul_pow_lt_factorial_sub
    (A ^ (1 / δ)) ((4 : ℝ) ^ (1 / δ)) 0] with n hn
  simp only [Nat.sub_zero] at hn
  have hfour : (((4 : ℝ) ^ (1 / δ)) ^ n) ^ δ = (4 : ℝ) ^ n := by
    rw [← Real.rpow_natCast_mul (by positivity), mul_comm (n : ℝ) δ,
      Real.rpow_mul_natCast (by positivity), hcancel _ (by norm_num)]
  calc
    A * (primorial n : ℝ) ≤ A * 4 ^ n := by
      exact mul_le_mul_of_nonneg_left (by exact_mod_cast primorial_le_4_pow n) hA
    _ = (A ^ (1 / δ) * ((4 : ℝ) ^ (1 / δ)) ^ n) ^ δ := by
      rw [Real.mul_rpow (Real.rpow_nonneg hA _) (by positivity), hcancel _ hA, hfour]
    _ ≤ (n.factorial : ℝ) ^ δ :=
      Real.rpow_le_rpow (mul_nonneg (Real.rpow_nonneg hA _) (by positivity)) hn.le hδ.le

/-- Assuming abc, for each positive real η there is a threshold after which the distance
from n! to every positive kth power is at least (n!)^(1 − 1/k − η). One threshold
works for every integer k ≥ 2. -/
theorem eventually_factorial_power_gap_of_abc (habc : AbcBound) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, ∀ m k : ℕ, 0 < m → 2 ≤ k →
      (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) ≤ (Nat.dist n.factorial (m ^ k) : ℝ) := by
  let ε := min (η / 2) (1 / 2)
  let a := 1 / (1 + ε)
  have hε : 0 < ε := lt_min (by linarith) (by norm_num)
  have hden : 0 < 1 + ε := by linarith
  have ha_le : a ≤ 1 := by
    change 1 / (1 + ε) ≤ 1
    apply (div_le_iff₀ hden).mpr
    linarith
  have ha_half : 1 / 2 ≤ a := by
    apply (le_div_iff₀ hden).mpr
    linarith [min_le_right (η / 2) (1 / 2)]
  have ha_loss : 1 - η / 2 ≤ a := by
    calc
      1 - η / 2 ≤ 1 - ε := by linarith [min_le_left (η / 2) (1 / 2)]
      _ ≤ a := (le_div_iff₀ hden).mpr (by nlinarith [sq_nonneg ε])
  obtain ⟨C, hC, hgap⟩ := factorial_power_gap_of_abc habc hε
  have hCa : 0 < C ^ a := Real.rpow_pos_of_pos (by linarith) _
  filter_upwards [eventually_constant_primorial_le_factorial_rpow hCa.le (show 0 < η / 2 by linarith),
    eventually_ge_atTop (2 : ℕ)] with n hsmall hn
  intro m k hm hk
  have hne : n.factorial ≠ m ^ k := GeneralPower.factorial_ne_power hn hk
  let g := n.factorial.gcd (m ^ k)
  let H := max n.factorial (m ^ k)
  have hfact : (1 : ℝ) ≤ n.factorial := Nat.one_le_cast.mpr (Nat.factorial_pos n)
  have hkR : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have hexp : 0 ≤ a - 1 / (k : ℝ) := by
    linarith [one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 2) hkR]
  have hprod : 0 < C ^ a * (primorial n : ℝ) :=
    mul_pos hCa (by exact_mod_cast primorial_pos n)
  have hg : (1 : ℝ) ≤ g := Nat.one_le_cast.mpr (Nat.gcd_pos_of_pos_left _ (Nat.factorial_pos n))
  have hhead : (n.factorial : ℝ) ^ (a - 1 / (k : ℝ)) ≤
      (g : ℝ) ^ (1 - a) * (H : ℝ) ^ (a - 1 / (k : ℝ)) := by
    calc
      _ ≤ (H : ℝ) ^ (a - 1 / (k : ℝ)) :=
        Real.rpow_le_rpow (Nat.cast_nonneg _) (by exact_mod_cast le_max_left n.factorial (m ^ k)) hexp
      _ ≤ _ := le_mul_of_one_le_left (Real.rpow_nonneg (Nat.cast_nonneg H) _)
        (Real.one_le_rpow hg (sub_nonneg.mpr ha_le))
  refine le_trans ((le_div_iff₀ hprod).mpr ?_) (hgap n m k hm hk hne)
  calc
    (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) * (C ^ a * (primorial n : ℝ))
        ≤ (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) * (n.factorial : ℝ) ^ (η / 2) :=
      mul_le_mul_of_nonneg_left hsmall (Real.rpow_nonneg (Nat.cast_nonneg _) _)
    _ = (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η + η / 2) :=
      (Real.rpow_add (by linarith) _ _).symm
    _ ≤ (n.factorial : ℝ) ^ (a - 1 / (k : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le hfact (by linarith)
    _ ≤ _ := hhead

end Brocard
