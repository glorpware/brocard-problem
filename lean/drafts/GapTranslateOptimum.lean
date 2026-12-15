import drafts.GapTranslateCount

/-!
Claim W1.13, rounding. When at most b d pairs have any given gap d,
the number k of hits in a span H satisfies 8 (k − 1)³ ≤ 9 b H²
with natural subtraction. This includes empty sets and zero span.

Uncompiled draft. Cubing the optimized estimate keeps the conclusion
an integer inequality, with the original leading constant.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

/-- Rounding to a positive integer costs at most the constant term of the cubic. -/
private theorem rounded {y : ℝ} (hy : 0 ≤ y) :
    ∃ D : ℕ, ((D : ℝ) + 1 - y) ^ 2 * ((D : ℝ) + 1 + 2 * y) ≤ (D : ℝ) + 1 := by
  by_cases hs : y < 1 / 2
  · refine ⟨0, ?_⟩
    rw [Nat.cast_zero]
    nlinarith only [mul_nonneg (sq_nonneg y) (show 0 ≤ 3 - 2 * y by linarith)]
  let n := ⌊y + 1 / 2⌋₊
  have hn : 1 ≤ n := (Nat.one_le_floor_iff (y + 1 / 2)).mpr (by linarith)
  have hlo : (n : ℝ) ≤ y + 1 / 2 := Nat.floor_le (show 0 ≤ y + 1 / 2 by linarith)
  have hhi : y + 1 / 2 < (n : ℝ) + 1 := Nat.lt_floor_add_one (y + 1 / 2)
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn
  have hsq : ((n : ℝ) - y) ^ 2 ≤ 1 / 4 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr hhi.le)]
  refine ⟨n - 1, ?_⟩
  rw [Nat.cast_sub hn, Nat.cast_one, sub_add_cancel]
  have hmul := mul_le_mul_of_nonneg_right hsq
    (show 0 ≤ (n : ℝ) + 2 * y by positivity)
  linarith

private theorem round_bound {k H b D : ℕ} {y : ℝ}
    (ht : (D + 1) * k ≤ H + D + 1 + b * (D + 2).choose 3)
    (hy : (b : ℝ) * y ^ 3 = 3 * H)
    (hr : ((D : ℝ) + 1 - y) ^ 2 * ((D : ℝ) + 1 + 2 * y) ≤ (D : ℝ) + 1) :
    2 * ((k : ℝ) - 1) ≤ b * y ^ 2 := by
  have hc : (6 : ℝ) * (D + 2).choose 3 = (D : ℝ) * ((D : ℝ) + 1) * ((D : ℝ) + 2) := by
    exact_mod_cast six_choose D
  have ht' : ((D : ℝ) + 1) * k ≤ H + (D : ℝ) + 1 + b * ((D + 2).choose 3 : ℝ) := by
    exact_mod_cast ht
  have he := congrArg (fun z : ℝ => (b : ℝ) * z) hc
  have hm := mul_le_mul_of_nonneg_left hr (Nat.cast_nonneg b : 0 ≤ (b : ℝ))
  apply le_of_mul_le_mul_left _ (show (0 : ℝ) < 3 * ((D : ℝ) + 1) by positivity)
  nlinarith only [ht', he, hm, hy]

/-- Optimizing all integer translate counts, without an additive rounding loss. -/
theorem optimized_count {T : Finset ℕ} {n H b : ℕ} (ht : T ⊆ Icc n (n + H))
    (hb : 0 < b)
    (hg : ∀ d : ℕ, 0 < d → (T.filter fun i => i + d ∈ T).card ≤ b * d) :
    8 * (T.card - 1) ^ 3 ≤ 9 * b * H ^ 2 := by
  by_cases hk : 1 ≤ T.card
  · let y : ℝ := (3 * (H : ℝ) / b) ^ ((3 : ℝ)⁻¹)
    have hw : 0 ≤ 3 * (H : ℝ) / b := by positivity
    have hy : (b : ℝ) * y ^ 3 = 3 * H := by
      have hpow : y ^ 3 = 3 * (H : ℝ) / b :=
        Real.rpow_inv_natCast_pow hw (by decide : (3 : ℕ) ≠ 0)
      rw [hpow, mul_div_cancel₀ _ (by positivity : (b : ℝ) ≠ 0)]
    obtain ⟨D, hr⟩ := rounded (show 0 ≤ y by exact Real.rpow_nonneg hw _)
    have h := round_bound (translate_count ht hg D) hy hr
    have hk' : (1 : ℝ) ≤ T.card := by exact_mod_cast hk
    have hc : (8 : ℝ) * ((T.card - 1 : ℕ) : ℝ) ^ 3 ≤ 9 * b * (H : ℝ) ^ 2 := by
      rw [Nat.cast_sub hk, Nat.cast_one]
      calc
        _ = (2 * ((T.card : ℝ) - 1)) ^ 3 := by ring
        _ ≤ ((b : ℝ) * y ^ 2) ^ 3 := pow_le_pow_left₀ (by linarith) h 3
        _ = (b : ℝ) * (b * y ^ 3) ^ 2 := by ring
        _ = _ := by rw [hy]; ring
    exact_mod_cast hc
  · rw [Nat.sub_eq_zero_of_le (by omega : T.card ≤ 1)]
    simp

end Brocard.Draft.FactorialGaps
