import drafts.UnitExchangeDrop

/-!
Claim A4.71. For positive initial integer pairs and unit coefficients,
if the second ratio is nontrivial and at least as far from one on a log
scale, the smaller first log cannot exceed λ times the larger second log.

Uncompiled draft. One may fill the sequence with zeros after the first
zero. The recurrence inequalities are used only at positive pairs.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

private theorem ratio_bound {a b : ℝ} (hb : 1 ≤ b) (hab : b + 1 ≤ a) :
    a ^ 2 * (a * b ^ 4 + 1) < b ^ 2 * (b * a ^ 4 - 1) := by
  have ha : 2 ≤ a := by linarith
  have hp : 0 < a := by linarith
  have h₁ : a ^ 2 + b ^ 2 < a ^ 3 := by
    have hs : b ^ 2 < a ^ 2 := by nlinarith
    nlinarith only [hs, mul_le_mul_of_nonneg_right ha (sq_nonneg a)]
  have h₂ : 1 ≤ b ^ 3 * (a - b) := one_le_mul_of_one_le_of_one_le
    (one_le_pow₀ hb) (by linarith)
  have h₃ := mul_le_mul_of_nonneg_left h₂ (pow_pos hp 3).le
  linarith only [h₁, h₃]

private theorem numerator_bound {a b : ℝ} (hb : 1 ≤ b) (hab : b + 1 ≤ a) :
    log (b * a ^ 4 + 1) < rate * log a + (5 - rate) * log b := by
  have ha : 2 ≤ a := by linarith
  have hp : 0 < a := by linarith
  have hq : 0 < b := by linarith
  have hf : 0 < b * a ^ 4 := by positivity
  have h₁ : 1 / a ≤ log a - log b := by
    have h := log_le_sub_one_of_pos (div_pos hq hp)
    rw [log_div hq.ne' hp.ne'] at h
    have h' : 1 / a + b / a ≤ 1 := by
      rw [← add_div, div_le_iff₀ hp]
      linarith
    linarith
  have h₂ : 1 / (b * a ^ 4) < (rate - 4) * (1 / a) := by
    have hc : 2 ≤ b * a ^ 3 := by
      have h := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 2) ha 3
      nlinarith only [hb, h, mul_le_mul_of_nonneg_left h hq.le]
    have hm : 1 < (rate - 4) * (b * a ^ 3) := by
      nlinarith only [rate_bounds.1, hc, mul_le_mul_of_nonneg_left hc
        (show 0 ≤ rate - 4 by linarith [rate_bounds.1])]
    rw [div_lt_iff₀ hf]
    convert hm using 1
    field_simp <;> ring
  have h₃ := log_le_sub_one_of_pos (div_pos (show 0 < b * a ^ 4 + 1 by linarith) hf)
  rw [log_div (by positivity) hf.ne', log_mul hq.ne' (pow_ne_zero _ hp.ne'), log_pow,
    add_div, div_self hf.ne'] at h₃
  norm_num only [Nat.cast_ofNat] at h₃
  linarith only [h₂, h₃, mul_le_mul_of_nonneg_left h₁
    (show 0 ≤ rate - 4 by linarith [rate_bounds.1])]

private def ActivePair (p q a b : ℤ) : Prop :=
  0 < p ∧ 0 < q ∧ 0 < a ∧ 0 < b ∧ a ≠ b ∧
    |log p - log q| ≤ |log a - log b| ∧
    rate * max (log a) (log b) < min (log p) (log q)

private theorem swap_active {p q a b : ℤ} (h : ActivePair p q a b) :
    ActivePair q p b a := by
  obtain ⟨hp, hq, ha, hb, hn, hr, hm⟩ := h
  refine ⟨hq, hp, hb, ha, Ne.symm hn, ?_, ?_⟩
  · rwa [abs_sub_comm (log q), abs_sub_comm (log b)]
  · rwa [max_comm, min_comm]

private theorem ordered_step {p q a b u v : ℤ} (h : ActivePair p q a b) (hab : b < a)
    (hu : |(p : ℝ) * u - a * (b : ℝ) ^ 4| ≤ 1)
    (hv : |(q : ℝ) * v - b * (a : ℝ) ^ 4| ≤ 1) :
    ActivePair a b u v ∧ max u v < max a b := by
  obtain ⟨hp, hq, ha, hb, _, hr, hm⟩ := h
  have hp' : 0 < (p : ℝ) := by exact_mod_cast hp
  have hq' : 0 < (q : ℝ) := by exact_mod_cast hq
  have ha' : 0 < (a : ℝ) := by exact_mod_cast ha
  have hb' : 0 < (b : ℝ) := by exact_mod_cast hb
  have hb₁ : 1 ≤ (b : ℝ) := by exact_mod_cast (show 1 ≤ b by omega)
  have hab₁ : (b : ℝ) + 1 ≤ a := by exact_mod_cast (show b + 1 ≤ a by omega)
  have hlog := log_lt_log hb' (show (b : ℝ) < a by linarith)
  rw [abs_of_pos (sub_pos.mpr hlog)] at hr
  rw [max_eq_left hlog.le] at hm
  have hpu : 0 < (p : ℝ) * u := by
    have h₁ : (a : ℝ) ≤ a * (b : ℝ) ^ 4 := le_mul_of_one_le_right ha'.le (one_le_pow₀ hb₁)
    linarith only [h₁, (abs_le.mp hu).1, hb₁, hab₁]
  have hprod : (a : ℝ) ^ 2 * (p * (u : ℝ)) < (b : ℝ) ^ 2 * (q * (v : ℝ)) := by
    have h₁ := mul_le_mul_of_nonneg_left (abs_le.mp hu).2 (sq_nonneg (a : ℝ))
    have h₂ := mul_le_mul_of_nonneg_left (abs_le.mp hv).1 (sq_nonneg (b : ℝ))
    linarith only [h₁, h₂, ratio_bound hb₁ hab₁]
  have hu' : 0 < (u : ℝ) := (mul_pos_iff_of_pos_left hp').mp hpu
  have hqv : 0 < (q : ℝ) * v :=
    (mul_pos_iff_of_pos_left (pow_pos hb' 2)).mp ((mul_pos (pow_pos ha' 2) hpu).trans hprod)
  have hv' : 0 < (v : ℝ) := (mul_pos_iff_of_pos_left hq').mp hqv
  have hs : log a - log b < log v - log u := by
    have ht := log_lt_log (mul_pos (pow_pos ha' 2) hpu) hprod
    rw [log_mul (pow_ne_zero _ ha'.ne') hpu.ne', log_mul (pow_ne_zero _ hb'.ne') hqv.ne',
      log_mul hp'.ne' hu'.ne', log_mul hq'.ne' hv'.ne', log_pow, log_pow] at ht
    norm_num only [Nat.cast_ofNat] at ht
    linarith only [ht, (abs_le.mp hr).1]
  have huv : log u < log v := by linarith
  have hsmall : rate * log v < log b := by
    have h₁ := log_le_log hqv (show (q : ℝ) * v ≤ b * (a : ℝ) ^ 4 + 1 by
      linarith only [(abs_le.mp hv).2])
    rw [log_mul hq'.ne' hv'.ne'] at h₁
    have h₂ : log v < (5 - rate) * log b := by
      linarith only [h₁, numerator_bound hb₁ hab₁, hm.trans_le (min_le_right _ _)]
    have h₃ := mul_lt_mul_of_pos_left h₂ (show 0 < rate by linarith [rate_bounds.1])
    have h₄ := congrArg (fun z : ℝ => z * log b) rate_eq
    change rate ^ 2 * log b = (5 * rate - 1) * log b at h₄
    linarith only [h₃, h₄]
  have hu₀ : 0 < u := by exact_mod_cast hu'
  have hv₀ : 0 < v := by exact_mod_cast hv'
  have huvt : u < v := by exact_mod_cast (log_lt_log_iff hu' hv').mp huv
  have hvb : v < b := by
    have hn := log_nonneg (show 1 ≤ (v : ℝ) by exact_mod_cast (show 1 ≤ v by omega))
    have he : log v < log b := (le_mul_of_one_le_left hn
      (show 1 ≤ rate by linarith [rate_bounds.1])).trans_lt hsmall
    exact_mod_cast (log_lt_log_iff hv' hb').mp he
  refine ⟨⟨ha, hb, hu₀, hv₀, huvt.ne, ?_, ?_⟩, by omega⟩
  · rw [abs_of_pos (sub_pos.mpr hlog), abs_of_neg (sub_neg.mpr huv)]
    linarith
  · rwa [max_eq_right huv.le, min_eq_right hlog.le]

private theorem every_step {p q a b u v : ℤ} (h : ActivePair p q a b)
    (hu : |(p : ℝ) * u - a * (b : ℝ) ^ 4| ≤ 1)
    (hv : |(q : ℝ) * v - b * (a : ℝ) ^ 4| ≤ 1) :
    ActivePair a b u v ∧ max u v < max a b := by
  rcases lt_or_gt_of_ne h.2.2.2.2.1 with hab | hba
  · obtain ⟨h', hm⟩ := ordered_step (swap_active h) hab hv hu
    exact ⟨swap_active h', by omega⟩
  · exact ordered_step h hba hu hv

/-- Only integrality and the two error bounds of size one enter the descent. -/
theorem unit_log_bound (a b : ℕ → ℤ) (ha₀ : 0 < a 0) (hb₀ : 0 < b 0)
    (ha₁ : 0 < a 1) (hb₁ : 0 < b 1) (hne : a 1 ≠ b 1)
    (hr : |log (a 0) - log (b 0)| ≤ |log (a 1) - log (b 1)|)
    (step : ∀ i : ℕ, 0 < a i → 0 < b i → 0 < a (i + 1) → 0 < b (i + 1) →
      |(a i : ℝ) * a (i + 2) - a (i + 1) * (b (i + 1) : ℝ) ^ 4| ≤ 1 ∧
      |(b i : ℝ) * b (i + 2) - b (i + 1) * (a (i + 1) : ℝ) ^ 4| ≤ 1) :
    min (log (a 0)) (log (b 0)) ≤ rate * max (log (a 1)) (log (b 1)) := by
  by_contra! h
  have hall : ∀ i : ℕ, ActivePair (a i) (b i) (a (i + 1)) (b (i + 1)) ∧
      max (a (i + 1)) (b (i + 1)) + (i : ℤ) ≤ max (a 1) (b 1) := by
    intro i
    induction i with
    | zero =>
      exact ⟨⟨ha₀, hb₀, ha₁, hb₁, hne, hr, h⟩, by simp⟩
    | succ i ih =>
      obtain ⟨hact, hdec⟩ := ih
      obtain ⟨hu, hv⟩ := step i hact.1 hact.2.1 hact.2.2.1 hact.2.2.2.1
      obtain ⟨hn, hlt⟩ := every_step hact hu hv
      refine ⟨hn, ?_⟩
      change max (a (i + 2)) (b (i + 2)) + (↑(i + 1) : ℤ) ≤ _
      omega
  obtain ⟨hact, hdec⟩ := hall (max (a 1) (b 1)).toNat
  have hp := hact.2.2.1
  omega

end Brocard.Draft.UnitHeight.Exchange
