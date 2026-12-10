import Brocard.Geometry.GcdGapFrontier
import Brocard.Generalized.FactorialNotPower
import Mathlib.Order.Filter.AtTopBot.Floor

/-!
Claim J8.2. The uniform eventual gap bound retains the kth root of the gcd.
The threshold is uniform in both the positive base and all exponents k ≥ 2.
-/

namespace Brocard.GcdGapFrontier

private theorem eventually_constant_primorial_le_factorial_rpow
    {A δ : ℝ} (hA : 0 ≤ A) (hδ : 0 < δ) :
    ∀ᶠ n : ℕ in Filter.atTop, A * (primorial n : ℝ) ≤ (n.factorial : ℝ) ^ δ := by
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

/-- The eventual factorial gap lower bound retains the complete kth-root cost
of the gcd. The same threshold works for every positive base and every k ≥ 2. -/
theorem eventually_factorial_power_gap_of_abc (habc : Brocard.AbcBound)
    {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ m k : ℕ, 0 < m → 2 ≤ k →
      (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) *
        (n.factorial.gcd (m ^ k) : ℝ) ^ (1 / (k : ℝ)) ≤
      (Nat.dist n.factorial (m ^ k) : ℝ) := by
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
  filter_upwards [eventually_constant_primorial_le_factorial_rpow hCa.le
    (show 0 < η / 2 by linarith), Filter.eventually_ge_atTop (2 : ℕ)] with n hsmall hn
  intro m k hm hk
  have hne : n.factorial ≠ m ^ k := Brocard.GeneralPower.factorial_ne_power hn hk
  let g := n.factorial.gcd (m ^ k)
  let H := max n.factorial (m ^ k)
  have hfact : (1 : ℝ) ≤ n.factorial := Nat.one_le_cast.mpr (Nat.factorial_pos n)
  have hkR : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have hexp : 0 ≤ a - 1 / (k : ℝ) := by
    linarith [one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 2) hkR]
  have hprod : 0 < C ^ a * (primorial n : ℝ) :=
    mul_pos hCa (by exact_mod_cast primorial_pos n)
  have hg : (1 : ℝ) ≤ g := Nat.one_le_cast.mpr
    (Nat.gcd_pos_of_pos_left _ (Nat.factorial_pos n))
  have hhead : (n.factorial : ℝ) ^ (a - 1 / (k : ℝ)) * (g : ℝ) ^ (1 / (k : ℝ)) ≤
      (g : ℝ) ^ (1 - a + 1 / (k : ℝ)) * (H : ℝ) ^ (a - 1 / (k : ℝ)) := by
    rw [mul_comm ((g : ℝ) ^ _)]
    apply mul_le_mul
    · exact Real.rpow_le_rpow (Nat.cast_nonneg _)
        (by exact_mod_cast le_max_left n.factorial (m ^ k)) hexp
    · exact Real.rpow_le_rpow_of_exponent_le hg (by linarith)
    · positivity
    · positivity
  refine le_trans ((le_div_iff₀ hprod).mpr ?_) (hgap n m k hm hk hne)
  calc
    ((n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) * (g : ℝ) ^ (1 / (k : ℝ))) *
        (C ^ a * (primorial n : ℝ))
      ≤ ((n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η) * (g : ℝ) ^ (1 / (k : ℝ))) *
          (n.factorial : ℝ) ^ (η / 2) := by
        gcongr
    _ = (n.factorial : ℝ) ^ (1 - 1 / (k : ℝ) - η + η / 2) *
        (g : ℝ) ^ (1 / (k : ℝ)) := by
      rw [mul_right_comm, ← Real.rpow_add (by linarith)]
    _ ≤ (n.factorial : ℝ) ^ (a - 1 / (k : ℝ)) * (g : ℝ) ^ (1 / (k : ℝ)) := by
      apply mul_le_mul_of_nonneg_right
        (Real.rpow_le_rpow_of_exponent_le hfact (by linarith))
      positivity
    _ ≤ _ := hhead

end Brocard.GcdGapFrontier
