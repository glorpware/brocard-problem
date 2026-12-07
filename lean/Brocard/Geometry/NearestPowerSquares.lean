import Brocard.Geometry.UniformPowerGap
import Brocard.Generalized.FactorialNotPower

/-!
Claim E1.5. Assuming abc, for all sufficiently large n, the nearest positive perfect powers
strictly below and above n! are the squares of floor(√(n!)) and ceil(√(n!)),
respectively. Each of these squares has no representation as a power with exponent
at least three.
-/

namespace Brocard

open Filter

private theorem square_interval_width {F : ℕ} (hF : 4 ^ 12 ≤ F) :
    2 * (F.sqrt : ℝ) + 1 < (F : ℝ) ^ (7 / 12 : ℝ) := by
  have hF₁ : 1 ≤ (F : ℝ) := by exact_mod_cast (show 1 ≤ F by omega)
  have hroot : (F.sqrt : ℝ) ≤ (F : ℝ) ^ (1 / 2 : ℝ) := by
    rw [← Real.sqrt_eq_rpow]
    exact Real.le_sqrt_of_sq_le (by exact_mod_cast Nat.sqrt_le' F)
  have hhalf : 1 ≤ (F : ℝ) ^ (1 / 2 : ℝ) := Real.one_le_rpow hF₁ (by norm_num)
  have htwelve : (4 : ℝ) ≤ (F : ℝ) ^ (1 / 12 : ℝ) := by
    have h := Real.rpow_le_rpow (by positivity : (0 : ℝ) ≤ 4 ^ (12 : ℕ))
      (by exact_mod_cast hF : (4 : ℝ) ^ (12 : ℕ) ≤ F) (by norm_num : (0 : ℝ) ≤ 1 / 12)
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h
    norm_num at h
    exact h
  calc
    2 * (F.sqrt : ℝ) + 1 < (F : ℝ) ^ (1 / 2 : ℝ) * 4 := by linarith
    _ ≤ (F : ℝ) ^ (1 / 2 : ℝ) * (F : ℝ) ^ (1 / 12 : ℝ) :=
      mul_le_mul_of_nonneg_left htwelve (by positivity)
    _ = (F : ℝ) ^ (7 / 12 : ℝ) := by
      rw [← Real.rpow_add (by linarith : (0 : ℝ) < F)]
      norm_num

/-- Assuming abc, for all sufficiently large n, the nearest positive perfect powers
strictly below and above n! are the squares of floor(√(n!)) and ceil(√(n!)),
respectively. Each of these squares has no representation as a power with exponent
at least three. -/
theorem eventually_square_bracket_of_abc (habc : AbcBound) :
    ∀ᶠ n : ℕ in atTop,
      let s := n.factorial.sqrt
      0 < s ∧ s ^ 2 < n.factorial ∧ n.factorial < (s + 1) ^ 2 ∧
      ∀ m k : ℕ, 0 < m → 2 ≤ k → s ^ 2 ≤ m ^ k → m ^ k ≤ (s + 1) ^ 2 →
        k = 2 ∧ (m = s ∨ m = s + 1) := by
  have hgap := eventually_factorial_power_gap_of_abc habc (by norm_num : (0 : ℝ) < 1 / 12)
  filter_upwards [hgap, eventually_ge_atTop (4 ^ 12 : ℕ)] with n hgapn hn
  let F := n.factorial
  let s := F.sqrt
  have hn₂ : 2 ≤ n := by omega
  have hF : 4 ^ 12 ≤ F := hn.trans (Nat.self_le_factorial _)
  have hF₁ : 1 ≤ (F : ℝ) := by exact_mod_cast (show 1 ≤ F by omega)
  have hlo : s ^ 2 < F := lt_of_le_of_ne (Nat.sqrt_le' _) (GeneralPower.factorial_ne_power hn₂ (by decide)).symm
  have hhi : F < (s + 1) ^ 2 := Nat.lt_succ_sqrt' _
  refine ⟨Nat.sqrt_pos.mpr (Nat.factorial_pos _), hlo, hhi, ?_⟩
  intro m k hm hk hx hy
  change s ^ 2 ≤ m ^ k at hx
  change m ^ k ≤ (s + 1) ^ 2 at hy
  have hk₂ : k = 2 := by
    by_contra hne
    have hk₃ : (3 : ℝ) ≤ k := by exact_mod_cast (show 3 ≤ k by omega)
    have hrecip : 1 / (k : ℝ) ≤ 1 / 3 := div_le_div_of_nonneg_left (by norm_num) (by norm_num) hk₃
    have he : (7 / 12 : ℝ) ≤ 1 - 1 / (k : ℝ) - 1 / 12 := by linarith
    have hlarge := (Real.rpow_le_rpow_of_exponent_le hF₁ he).trans
      (hgapn m k hm hk)
    have hw : Nat.dist F (m ^ k) ≤ 2 * s + 1 := by
      have hspan : (s + 1) ^ 2 = s ^ 2 + 2 * s + 1 := by ring
      rcases le_total F (m ^ k) with h | h
      · rw [Nat.dist_eq_sub_of_le h]; omega
      · rw [Nat.dist_eq_sub_of_le_right h]; omega
    have hw' : (Nat.dist F (m ^ k) : ℝ) ≤ 2 * (s : ℝ) + 1 := by exact_mod_cast hw
    exact (not_lt_of_ge (hlarge.trans hw')) (square_interval_width hF)
  subst k
  have hbase := (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp hx
  have hbase' := (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp hy
  change 2 = 2 ∧ (m = s ∨ m = s + 1)
  exact ⟨rfl, by omega⟩

end Brocard
