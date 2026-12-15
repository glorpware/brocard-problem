-- --- Imports --- --

import drafts.ConditionalHeight.Signs
import drafts.ConditionalHeight.LogBounds

/-!
Claim E8.3. The printed two-layer inequality and the first-coefficient rules
imply H.

Partial uncompiled draft. This file proves the real integral bounds in (11)
at the chosen weights and combines the two estimates over finite places.
The construction of the points, their heights, the local change of coordinates
and the application of Corollary 3.5 are in §3 of the source comparison.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Printed

open Real MeasureTheory Set

-- --- Integrals on positive intervals --- --

----------------------------------------------------------------
/-- Two-layer integrand including the factor from logarithmic measure. -/
private def integrand (c d w x : ℝ) : ℝ :=
  min w (min (d / x) (2 * c / x - w)) / x

----------------------------------------------------------------
/-- The objective at a prescribed nonnegative test weight, including the factor 3/2. -/
def trial (S c d w : ℝ) : ℝ :=
  3 / 2 * ((∫ x in (1 : ℝ)..3, integrand c d w x) - S * w)

----------------------------------------------------------------
/-- The minimum is continuous on each positive closed subinterval. -/
private theorem integrable {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) (c d w : ℝ) :
    IntervalIntegrable (integrand c d w) volume a b := by
  apply ContinuousOn.intervalIntegrable_of_Icc hab
  have hx : ∀ x ∈ Icc a b, x ≠ 0 := fun x h => (ha.trans_le h.1).ne'
  have hdiv (v : ℝ) : ContinuousOn (fun x => v / x) (Icc a b) :=
    continuousOn_const.div continuousOn_id hx
  exact (continuousOn_const.inf ((hdiv d).inf
    ((hdiv (2 * c)).sub continuousOn_const))).div continuousOn_id hx

----------------------------------------------------------------
/-- On each subinterval the integrand is (A/x - B)/x. -/
private theorem integrate_piece {a b c d w : ℝ} (ha : 0 < a) (hab : a ≤ b)
    (A B : ℝ) (h : ∀ x ∈ Icc a b, integrand c d w x = (A / x - B) / x) :
    (∫ x in a..b, integrand c d w x) =
      (-A / b - B * log b) - (-A / a - B * log a) := by
  refine intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun x => -A / x - B * log x) ?_ (integrable ha hab c d w)
  intro x hx
  rw [uIcc_of_le hab] at hx
  have hx₀ := (ha.trans_le hx.1).ne'
  rw [h x hx]
  have hp := ((hasDerivAt_const x (-A)).fun_div (hasDerivAt_id' x) hx₀).sub
    ((Real.hasDerivAt_log hx₀).const_mul B)
  convert hp using 1
  field_simp <;> ring

----------------------------------------------------------------
/-- With nonpositive derivative lower bound and zero contact, weight zero attains d. -/
theorem trial_zero (S : ℝ) {d : ℝ} (hd : d ≤ 0) : trial S 0 d 0 = d := by
  have he (x : ℝ) (hx : x ∈ Icc (1 : ℝ) 3) :
      integrand 0 d 0 x = (d / x - 0) / x := by
    have hdx := div_nonpos_of_nonpos_of_nonneg hd (zero_le_one.trans hx.1)
    simp [integrand, min_eq_right hdx, min_eq_left hdx]
  rw [trial, integrate_piece (by norm_num) (by norm_num) d 0 he]
  ring

----------------------------------------------------------------
/-- Below the transition the first entry is the minimum. -/
private theorem left_integral {c w y : ℝ} (hy : 1 ≤ y) (hw : 0 ≤ w) (h : w * y = c) :
    (∫ x in (1 : ℝ)..y, integrand c c w x) = w * log y := by
  have he (x : ℝ) (hx : x ∈ Icc (1 : ℝ) y) :
      integrand c c w x = (0 / x - -w) / x := by
    have hx₀ := zero_lt_one.trans_le hx.1
    have h₁ : w ≤ c / x :=
      (le_div_iff₀ hx₀).mpr ((mul_le_mul_of_nonneg_left hx.2 hw).trans_eq h)
    have h₂ : w ≤ 2 * c / x - w := by rw [mul_div_assoc]; linarith
    rw [integrand, min_eq_left (le_min h₁ h₂), zero_div, zero_sub, neg_neg]
  rw [integrate_piece zero_lt_one hy 0 (-w) he, log_one]
  ring

----------------------------------------------------------------
/-- Above the transition the last entry is the minimum. -/
private theorem right_integral {c w y : ℝ} (hy : y ≤ 3) (hy₀ : 0 < y) (hw : 0 ≤ w)
    (h : w * y = c) :
    (∫ x in y..3, integrand c c w x) = -2 * c / 3 - w * log 3 + 2 * w + w * log y := by
  have he (x : ℝ) (hx : x ∈ Icc y 3) :
      integrand c c w x = (2 * c / x - w) / x := by
    have h₁ : c / x ≤ w := (div_le_iff₀ (hy₀.trans_le hx.1)).mpr
      (h.symm.le.trans (mul_le_mul_of_nonneg_left hx.1 hw))
    have h₂ : 2 * c / x - w ≤ c / x := by rw [mul_div_assoc]; linarith
    rw [integrand, min_eq_right h₂, min_eq_right (h₂.trans h₁)]
  have h' : -(2 * c) / y = -(2 * w) := by
    apply (div_eq_iff hy₀.ne').mpr
    rw [← h]
    ring
  rw [integrate_piece hy₀ hy (2 * c) w he, h']
  ring

-- --- Evaluating the active gain --- --

----------------------------------------------------------------
/-- Both flag charges lie between zero and log 3. -/
private theorem charge (b : Bool) : 0 ≤ flagLog b ∧ flagLog b ≤ log 3 := by
  have hlog : 0 ≤ log 3 := log_nonneg (by norm_num)
  have hu (x : ℝ) (hx : 1 ≤ x) (hx' : x ≤ 3 ^ 4) :
      0 ≤ log x / 4 ∧ log x / 4 ≤ log 3 := by
    have h := log_le_log (zero_lt_one.trans_le hx) hx'
    rw [log_pow, Nat.cast_ofNat] at h
    exact ⟨div_nonneg (log_nonneg hx) (by norm_num), by linarith⟩
  cases b
  · exact hu 12 (by norm_num) (by norm_num)
  · exact hu (4 / 3) (by norm_num) (by norm_num)

----------------------------------------------------------------
/-- Split the integral at y, with y = c/w when c is positive. The same witness
works at zero credit, where no division by w is possible. -/
theorem trial_equal_depth (b : Bool) {c : ℝ} (hc : 0 ≤ c) :
    ∃ w : ℝ, 0 ≤ w ∧ rate b * c ≤ trial (flagLog b) c c w := by
  let S := flagLog b
  let y := sqrt 3 * exp (S / 2)
  let w := c / y
  have hy : 0 < y := by unfold y; positivity
  have hlog : log y = (log 3 + S) / 2 := by
    rw [show y = sqrt 3 * exp (S / 2) by rfl, log_mul (by positivity) (by positivity),
      log_sqrt (by norm_num), log_exp]
    ring
  obtain ⟨hs₁, hs₂⟩ := charge b
  have h₁ : 1 ≤ y := by
    apply (log_le_log_iff zero_lt_one hy).mp
    rw [log_one]
    change 0 ≤ S at hs₁
    linarith only [hlog, hs₁, log_three_bounds.1]
  have h₃ : y ≤ 3 := by
    apply (log_le_log_iff hy (by norm_num)).mp
    change S ≤ log 3 at hs₂
    linarith only [hlog, hs₂]
  have hw := div_nonneg hc hy.le
  have hc' : w * y = c := div_mul_cancel₀ c hy.ne'
  have hx : 3 * w = exp (-S / 2) * sqrt 3 * c := by
    rw [neg_div, exp_neg]
    unfold w y
    have hsq := sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
    field_simp
    <;> nlinarith only [congrArg (fun t : ℝ => c * t) hsq, hsq]
  refine ⟨w, hw, ?_⟩
  have hw' : 0 ≤ w := hw
  change rate b * c ≤ trial S c c w
  rw [trial, ← intervalIntegral.integral_add_adjacent_intervals
    (integrable zero_lt_one h₁ c c w) (integrable hy h₃ c c w),
    left_integral h₁ hw' hc', right_integral h₃ hy hw' hc']
  have hr : rate b < exp (-S / 2) * sqrt 3 - 1 := rate_lt b
  linarith only [mul_le_mul_of_nonneg_right hr.le hc, hx,
    congrArg (fun t : ℝ => w * t) hlog]

-- --- Aggregation over finite places --- --

----------------------------------------------------------------
/-- The two-layer inequality bounds the maximum over all nonnegative weights.
Only this upper-bound property is needed. The input is already in log p units. -/
def Dominates (p e : ℕ) (b : Bool) (B : ℝ) : Prop :=
  let c := if e = 1 then 0 else creditDepth p e * log p
  let d := if e = 1 then -(log p) / 2 else c
  ∀ w : ℝ, 0 ≤ w → trial (flagLog b) c d w ≤ B

----------------------------------------------------------------
/-- Supply the indicated lower bound in units of log p from one test weight. -/
private theorem credit_le {p e : ℕ} (hp : p.Prime) (he : e ≠ 0)
    (h₃ : p = 3 → 5 ≤ e) {b : Bool} {B : ℝ} (h : Dominates p e b B) :
    credit p e b * log p ≤ B := by
  have hl : 0 ≤ log p := log_nonneg (by exact_mod_cast hp.one_le)
  by_cases he' : e = 1
  · have ht := h 0 le_rfl
    simp only [ite_eq_left he'] at ht
    rw [trial_zero _ (by linarith : -(log p) / 2 ≤ 0)] at ht
    rw [credit, ite_eq_left he']
    linarith only [ht]
  have hc : 0 ≤ creditDepth p e := by
    unfold creditDepth
    split
    next h =>
      have h' : (5 : ℝ) ≤ e := by exact_mod_cast h₃ h
      linarith
    next =>
      have h' : (2 : ℝ) ≤ e := by exact_mod_cast (show 2 ≤ e by omega)
      linarith
  obtain ⟨w, hw, hval⟩ := trial_equal_depth b (mul_nonneg hc hl)
  have ht := h w hw
  simp only [ite_eq_right he'] at ht
  rw [credit, ite_eq_right he', mul_assoc]
  exact hval.trans ht

----------------------------------------------------------------
/-- For one place, add opposite contributions before taking the average. -/
theorem printed_pair {p e : ℕ} (hp : p.Prime) (he : e ≠ 0) (h₃ : p = 3 → 5 ≤ e)
    {b : Bool} {B₁ B₂ : ℝ} (h₁ : Dominates p e b B₁) (h₂ : Dominates p e (!b) B₂) :
    2 * (gain p e * log p) ≤ B₁ + B₂ := by
  have h := add_le_add (credit_le hp he h₃ h₁) (credit_le hp he h₃ h₂)
  rwa [← add_mul, credit_pair he h₃ b, mul_assoc] at h

----------------------------------------------------------------
/-- Sum the gains over the active places. V p lists the places above p. The two
upper bounds come from the two marks. Inactive places can be dropped because
weight zero gives a nonnegative contribution by `trial_zero` with d = 0. -/
theorem weighted_total {ι : Type*} {k N : ℕ} (h₃ : 5 ≤ N.factorization 3)
    (V : ℕ → Finset ι) (n B₁ B₂ : ℕ → ι → ℝ)
    (hn : ∀ p ∈ N.primeFactors, ∀ v ∈ V p, 0 ≤ n p v)
    (hn₁ : ∀ p ∈ N.primeFactors, ∑ v ∈ V p, n p v = 1)
    (h : ∀ p ∈ N.primeFactors, ∀ v ∈ V p, ∃ b : Bool,
      Dominates p (N.factorization p) b (B₁ p v) ∧
      Dominates p (N.factorization p) (!b) (B₂ p v))
    (h₁ : (∑ p ∈ N.primeFactors, ∑ v ∈ V p, n p v * B₁ p v) ≤
      log k / 3 + 1 + log 3 / 2)
    (h₂ : (∑ p ∈ N.primeFactors, ∑ v ∈ V p, n p v * B₂ p v) ≤
      log k / 3 + 1 + log 3 / 2) :
    (∑ p ∈ N.primeFactors, gain p (N.factorization p) * log p) ≤ log k / 3 + 3 := by
  have hp (p : ℕ) (hp : p ∈ N.primeFactors) :
      2 * (gain p (N.factorization p) * log p) ≤
        (∑ v ∈ V p, n p v * B₁ p v) + ∑ v ∈ V p, n p v * B₂ p v := by
    obtain ⟨hpr, hd, hN⟩ := Nat.mem_primeFactors.mp hp
    have he := (hpr.factorization_pos_of_dvd hN hd).ne'
    have h₃' : p = 3 → 5 ≤ N.factorization p := fun he => he.symm ▸ h₃
    have hv (v : ι) (hv : v ∈ V p) :
        n p v * (2 * (gain p (N.factorization p) * log p)) ≤
          n p v * B₁ p v + n p v * B₂ p v := by
      obtain ⟨b, hl, hr⟩ := h p hp v hv
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (printed_pair hpr he h₃' hl hr) (hn p hp v hv)
    have hs := Finset.sum_le_sum hv
    rwa [← Finset.sum_mul, hn₁ p hp, one_mul, Finset.sum_add_distrib] at hs
  have htotal := Finset.sum_le_sum hp
  rw [← Finset.mul_sum, Finset.sum_add_distrib] at htotal
  linarith only [htotal, h₁, h₂, log_three_bounds.2]

end Brocard.Draft.ConditionalHeight.Printed
