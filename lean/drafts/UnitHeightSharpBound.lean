import drafts.UnitExchangeOnes

/-!
Claim A4.75. For a full unit target of height H ≥ 2 accepting two
distinct assignments, N < H^((21+√21)/6).

Uncompiled draft of the final implication. The extraction of the
logarithmic data, integer separation and the growing-coefficient
obstruction are hypotheses. In the unit case the proof applies
the integer descent directly.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

/-- Data after sign reduction, integrality, the log estimates of A4.74
and the conditional obstruction of A4.72. D denotes s₀ − λ s₁. -/
structure SharpInput (R : ℝ) where
  D : ℝ
  m : ℝ
  γ : ℝ
  large : 512 < R
  gamma_nonneg : 0 ≤ γ
  drop : (3 * rate + 1) / 10 * m + (3 * rate - 1 / 2) * γ - 3 / R < D
  growing : m ≠ 0 → log 2 ≤ m ∧ (0.75 / R < m / 300 → D < 1.52 * m + 13 * γ)
  units : m = 0 → ∃ a b : ℕ → ℤ,
    0 < a 0 ∧ 0 < b 0 ∧ 0 < a 1 ∧ 0 < b 1 ∧ a 1 ≠ b 1 ∧
    D = (log (a 0) + log (b 0)) / 2 - rate * ((log (a 1) + log (b 1)) / 2) ∧
    |log (a 0) - log (b 0)| < 3 * γ + 0.75 / R ∧
    4 * γ - 0.75 / R < |log (a 1) - log (b 1)| ∧
    |log (a 1) - log (b 1)| < 4 * γ + 0.75 / R ∧
    100 / R < |log (a 1) - log (b 1)| ∧
    ∀ i : ℕ, 0 < a i → 0 < b i → 0 < a (i + 1) → 0 < b (i + 1) →
      |(a i : ℝ) * a (i + 2) - a (i + 1) * (b (i + 1) : ℝ) ^ 4| ≤ 1 ∧
      |(b i : ℝ) * b (i + 2) - b (i + 1) * (a (i + 1) : ℝ) ^ 4| ≤ 1

private theorem max_min_mean (x y : ℝ) :
    (x + y) / 2 - |x - y| / 2 = min x y ∧
      (x + y) / 2 + |x - y| / 2 = max x y := by
  rcases le_total x y with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h), min_eq_left h, max_eq_right h]
    constructor <;> ring
  · rw [abs_of_nonneg (sub_nonneg.mpr h), min_eq_right h, max_eq_left h]
    constructor <;> ring

theorem SharpInput.impossible {R : ℝ} (w : SharpInput R) : False := by
  have hδ : 0 < R⁻¹ := inv_pos.mpr (by linarith [w.large])
  have hs : R⁻¹ < 1 / 512 := by
    rw [← one_div R]
    exact one_div_lt_one_div_of_lt (by norm_num) w.large
  have hl : 4.79 < rate := by
    unfold rate
    nlinarith only [sq_sqrt (by norm_num : (0 : ℝ) ≤ 21), sqrt_nonneg (21 : ℝ)]
  have hγ := mul_le_mul_of_nonneg_right hl.le w.gamma_nonneg
  have hD := w.drop
  rw [div_eq_mul_inv (3 : ℝ) R] at hD
  by_cases hm : w.m = 0
  · obtain ⟨a, b, ha₀, hb₀, ha₁, hb₁, hn, he, h₀, h₁, h₂, h₃, step⟩ := w.units hm
    rw [hm, mul_zero] at hD
    rw [div_eq_mul_inv (0.75 : ℝ) R] at h₀ h₁ h₂
    rw [div_eq_mul_inv (100 : ℝ) R] at h₃
    have hm₁ := unit_log_bound a b ha₀ hb₀ ha₁ hb₁ hn
      (by linarith only [hδ, h₀, h₁, h₂, h₃]) step
    rw [← (max_min_mean _ _).1, ← (max_min_mean _ _).2] at hm₁
    have h₄ := mul_lt_mul_of_pos_left h₂ (show 0 < rate by linarith)
    have h₅ := mul_lt_mul_of_pos_right rate_bounds.2 hδ
    linarith only [hm₁, h₄, h₅, h₀, h₂, h₃, hδ, hγ, hD, he]
  · obtain ⟨h₂, hu⟩ := w.growing hm
    have hp : 2 / 3 < w.m := by linarith only [log_two_gt_d9, h₂]
    have h := hu (by
      rw [div_eq_mul_inv (0.75 : ℝ) R]
      linarith only [hs, hp])
    have hm₁ := mul_le_mul_of_nonneg_right hl.le (show 0 ≤ w.m by linarith)
    linarith only [h, hp, hD, hs, w.gamma_nonneg, hγ, hm₁]

/-- The data are required only in the putative counterexample range. -/
theorem two_assignment_strict {H N : ℝ} (hH : 1 < H) (hN : 0 < N)
    (data : ∀ R : ℝ, R = N / H ^ 4 → H ≤ R ^ (rate - 1) → Nonempty (SharpInput R)) :
    N < H ^ ((21 + √21) / 6 : ℝ) := by
  have hp : 0 < H := by linarith
  let R := N / H ^ 4
  have hR : 0 < R := div_pos hN (pow_pos hp _)
  have er : log R = log N - 4 * log H := by
    rw [show R = N / H ^ 4 from rfl, log_div hN.ne' (pow_ne_zero _ hp.ne'), log_pow]
    norm_num
  have he : (rate - 1) * ((21 + √21) / 6 - 4) = 1 := by
    unfold rate
    nlinarith only [sq_sqrt (by norm_num : (0 : ℝ) ≤ 21)]
  by_contra! h
  have hw := log_le_log (show 0 < H ^ ((21 + √21) / 6 : ℝ) by positivity) h
  rw [log_rpow hp] at hw
  have h₀ := mul_le_mul_of_nonneg_left hw (show 0 ≤ rate - 1 by linarith [rate_bounds.1])
  have hh : H ≤ R ^ (rate - 1) := by
    apply (log_le_log_iff hp (rpow_pos_of_pos hR _)).mp
    rw [log_rpow hR, er]
    have h₁ := congrArg (fun t : ℝ => t * log H) he
    change (rate - 1) * ((21 + √21) / 6 - 4) * log H = 1 * log H at h₁
    linarith only [h₀, h₁]
  obtain ⟨w⟩ := data R rfl hh
  exact w.impossible

end Brocard.Draft.UnitHeight.Exchange
