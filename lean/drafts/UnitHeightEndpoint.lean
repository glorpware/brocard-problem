import drafts.UnitExchangeDrop

/-!
Claim A4.70. For a unit target of height H ≥ 2 accepting two distinct
assignments, the modulus N satisfies N < 2 H^((21+√21)/6).

Uncompiled draft of the final deduction. The bound from A4.59 and
the existence of the logarithmic data from A4.67–69 in the specified
range are explicit inputs. The proof establishes both strict cutoffs
and the constant two.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

private theorem log_threshold {r h : ℝ} (hh : 0 < h) (h₇ : 7 * r < 2 * h)
    (hr : log 2 + ((21 + √21) / 6 - 4) * h ≤ r) :
    13 * log 2 < r ∧ 6 * log 2 < 4 * r - h ∧
      12 < rate * (4 * r - h) - r := by
  have h₂ : 2 / 3 < log 2 := by linarith [log_two_gt_d9]
  have hδ : (24 : ℝ) / 91 < (21 + √21) / 6 - 4 := by
    nlinarith only [sq_sqrt (by norm_num : (0 : ℝ) ≤ 21), sqrt_nonneg (21 : ℝ)]
  have hδ' := mul_lt_mul_of_pos_right hδ hh
  have hl := rate_bounds.1
  have he : (4 * rate - 1) * ((21 + √21) / 6 - 4) = rate := by
    unfold rate
    nlinarith only [sq_sqrt (by norm_num : (0 : ℝ) ≤ 21)]
  have hq := mul_le_mul_of_nonneg_left hr (by linarith : 0 ≤ 4 * rate - 1)
  have hw : 12 < (4 * rate - 1) * log 2 := by
    nlinarith only [h₂, hl, mul_pos (show 0 < 4 * rate - 19 by linarith)
      (show 0 < log 2 - 2 / 3 by linarith)]
  rw [mul_add, ← mul_assoc (4 * rate - 1) _ h, he] at hq
  refine ⟨by linarith only [hδ', hr, h₇], by linarith only [hδ', hr, h₇, h₂], ?_⟩
  nlinarith only [hq, hw]

/-- The upper estimate on the mean and the two input errors are all that is needed
from the exchange argument once the two initial cutoffs have been reached. -/
theorem two_assignment_bound {N H : ℝ} (hN : 0 < N) (hH : 1 < H) (h₇ : N ^ 7 < H ^ 30)
    (data : ∀ R X : ℝ, R = N / H ^ 4 → X = R ^ 4 / H → 8192 < R → 64 < X →
      ∃ t m γ s : ℝ, 0 ≤ m ∧ 0 ≤ γ ∧
        |log R - 2 * log X - 5 * t + m - 5 * γ| ≤ 14 * R⁻¹ ∧
        |s - t + m / 2 + 2 * γ| ≤ 8 * R⁻¹ ∧
        (log R + t) / 2 - rate * s < 3 / 2 * m + 13 * γ + 4) :
    N < 2 * H ^ ((21 + √21) / 6 : ℝ) := by
  have hp : 0 < H := by linarith
  let R := N / H ^ 4
  let X := R ^ 4 / H
  have hr : 0 < R := by dsimp only [R]; positivity
  have hx : 0 < X := by dsimp only [X]; positivity
  have er : log R = log N - 4 * log H := by
    rw [log_div hN.ne' (pow_ne_zero _ hp.ne'), log_pow]
    norm_num
  have ex : log X = 4 * log R - log H := by
    rw [log_div (pow_ne_zero _ hr.ne') hp.ne', log_pow]
    norm_num
  have hprev := log_lt_log (pow_pos hN 7) h₇
  rw [log_pow, log_pow] at hprev
  norm_num at hprev
  by_contra! h
  have ht := log_le_log (show 0 < 2 * H ^ ((21 + √21) / 6 : ℝ) by positivity) h
  rw [log_mul (by norm_num) (by positivity), log_rpow hp] at ht
  obtain ⟨hr', hx', hg⟩ := log_threshold (r := log R) (log_pos hH)
    (by linarith only [hprev, er]) (by linarith only [ht, er])
  have hR : 8192 < R := by
    apply (log_lt_log_iff (by norm_num) hr).mp
    rw [show (8192 : ℝ) = 2 ^ 13 by norm_num, log_pow]
    simpa only [Nat.cast_ofNat] using hr'
  have hX : 64 < X := by
    apply (log_lt_log_iff (by norm_num) hx).mp
    rw [show (64 : ℝ) = 2 ^ 6 by norm_num, log_pow, ex]
    simpa only [Nat.cast_ofNat] using hx'
  obtain ⟨t, m, γ, s, hm, hγ, h₁, h₂, hu⟩ := data R X rfl rfl hR hX
  have hb := first_drop hm hγ (inv_nonneg.mpr hr.le) h₁ h₂
  rw [← ex] at hg
  have h₃ : 21 / 5 < (rate - 3) / 5 * (rate * log X - log R) := by
    have h₄ := mul_lt_mul_of_pos_right (show 7 / 20 < (rate - 3) / 5 by
      linarith [rate_bounds.1]) (show 0 < rate * log X - log R by linarith)
    linarith
  have h₅ : R⁻¹ ≤ 1 / 8192 := by
    rw [← one_div]
    exact one_div_le_one_div_of_le (by norm_num) hR.le
  linarith only [hb, hu, h₃, h₅]

end Brocard.Draft.UnitHeight.Exchange
