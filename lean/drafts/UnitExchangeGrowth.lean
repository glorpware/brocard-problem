import Mathlib

/-!
Claim A4.68. Before a first zero, the logarithm Z of the indicated
rational cannot vanish. Its separation from zero exceeds the error
in the recurrence, so its absolute value increases.

Uncompiled draft of the last part of the argument. The bound for
the numerator and denominator, the lower bound for the means and
the estimates for the recurrence error are explicit hypotheses.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open Real

private theorem log_gap {a b : ℕ} {B : ℝ} (ha : 0 < a) (hab : a < b)
    (hb : (b : ℝ) ≤ exp B) : exp (-B) ≤ log b - log a := by
  have h₁ : 0 < (a : ℝ) := by exact_mod_cast ha
  have h₂ : 0 < (b : ℝ) := by exact_mod_cast ha.trans hab
  have h₃ : (a : ℝ) + 1 ≤ b := by exact_mod_cast (Nat.succ_le_of_lt hab)
  have h := log_le_sub_one_of_pos (div_pos h₁ h₂)
  rw [log_div h₁.ne' h₂.ne'] at h
  calc
    exp (-B) ≤ (b : ℝ)⁻¹ := by
      rw [exp_neg, ← one_div (exp B), ← one_div (b : ℝ)]
      exact one_div_le_one_div_of_le h₂ hb
    _ ≤ 1 - (a : ℝ) / b := by
      rw [← one_div, le_sub_iff_add_le, ← add_div, div_le_iff₀ h₂]
      linarith
    _ ≤ _ := by linarith

/-- Integer separation without a lowest-terms hypothesis. -/
theorem rational_log_separation {z B : ℝ} (hz : z ≠ 0)
    (h : ∃ a b : ℕ, 0 < a ∧ 0 < b ∧ (a : ℝ) ≤ exp B ∧ (b : ℝ) ≤ exp B ∧
      z = log a - log b) : exp (-B) ≤ |z| := by
  obtain ⟨a, b, ha, hb, ha', hb', he⟩ := h
  rcases lt_trichotomy a b with hab | hab | hab
  · have h₁ := log_gap ha hab hb'
    linarith [neg_le_abs z]
  · exact (hz (by rw [he, hab, sub_self])).elim
  · have h₁ := log_gap hb hab ha'
    linarith [le_abs_self z]

private theorem errors_smaller {s : ℝ} (hs : 17 < s) :
    3 * exp (-4 * s) < exp (-(15 * s / 4)) ∧
      12 * exp (-17 * s / 4) < exp (-(15 * s / 4)) := by
  have h : 5 < exp (s / 4) := by linarith [add_one_le_exp (s / 4)]
  constructor
  · calc
      _ < exp (s / 4) * exp (-4 * s) :=
        mul_lt_mul_of_pos_right (by linarith) (exp_pos _)
      _ = _ := by rw [← exp_add]; ring_nf
  · have hg : 12 < exp (s / 4) * exp (s / 4) := by nlinarith
    calc
      _ < exp (s / 4) * exp (s / 4) * exp (-17 * s / 4) :=
        mul_lt_mul_of_pos_right hg (exp_pos _)
      _ = _ := by rw [← exp_add, ← exp_add]; ring_nf

private theorem growth {x y z : ℝ} (hx : |x| < |y|) (hz : |z - 3 * y + x| < |y|) :
    |y| < |z| := by
  have hu := (abs_lt.mp hx)
  have hv := (abs_lt.mp hz)
  rcases le_total 0 y with hy | hy
  · rw [abs_of_nonneg hy] at hu hv ⊢
    linarith [le_abs_self z]
  · rw [abs_of_nonpos hy] at hu hv ⊢
    linarith [neg_le_abs z]

/-- Generic separation step allowing different uniform constants in the error. -/
theorem no_zero_of_separation {c : ℝ} (Z s : ℕ → ℝ) {i : ℕ} (hi : 1 ≤ i) (h₁ : Z 1 ≠ 0)
    (h₀ : |4 * Z 0 / 3 - Z 1| ≤ exp (-4 * s 1))
    (hs : ∀ j, 1 ≤ j → j < i →
      3 * exp (-4 * s j) < exp (-(15 * s j / 4)) ∧
        c * exp (-17 * s j / 4) < exp (-(15 * s j / 4)))
    (hr : ∀ j, 1 ≤ j → j < i → ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      (a : ℝ) ≤ exp (15 * s j / 4) ∧ (b : ℝ) ≤ exp (15 * s j / 4) ∧
      Z j = log a - log b)
    (he : ∀ j, 1 ≤ j → j < i →
      |Z (j + 1) - 3 * Z j + Z (j - 1)| ≤ c * exp (-17 * s j / 4)) :
    Z i ≠ 0 := by
  by_cases h : i = 1
  · rwa [h]
  have hi' : 1 < i := by omega
  have hinit : |Z 0| < |Z 1| := by
    have hsep := rational_log_separation h₁ (hr 1 le_rfl hi')
    have hsmall := (hs 1 le_rfl hi').1.trans_le hsep
    have hL := (neg_le_abs (4 * Z 0 / 3 - Z 1)).trans h₀
    have hU := (le_abs_self (4 * Z 0 / 3 - Z 1)).trans h₀
    apply abs_lt.mpr
    constructor <;> linarith [le_abs_self (Z 1), neg_le_abs (Z 1)]
  have hg : ∀ j : ℕ, 1 ≤ j → j ≤ i → |Z (j - 1)| < |Z j| := by
    intro j hj
    induction j, hj using Nat.le_induction with
    | base =>
      intro _
      exact hinit
    | succ j hj ih =>
      intro hj'
      have hjlt : j < i := by omega
      have hprev := ih hjlt.le
      have hn : Z j ≠ 0 := abs_pos.mp ((abs_nonneg _).trans_lt hprev)
      have hsep := rational_log_separation hn (hr j hj hjlt)
      have he' := (hs j hj hjlt).2.trans_le hsep
      exact growth hprev ((he j hj hjlt).trans_lt he')
  exact abs_pos.mp ((abs_nonneg _).trans_lt (hg i hi le_rfl))

/-- At a simultaneous zero after step i the proof would give Z i = 0. -/
theorem no_zero_log (Z s : ℕ → ℝ) {i : ℕ} (hi : 1 ≤ i) (h₁ : Z 1 ≠ 0)
    (h₀ : |4 * Z 0 / 3 - Z 1| ≤ exp (-4 * s 1))
    (hs : ∀ j, 1 ≤ j → j < i → 17 < s j)
    (hr : ∀ j, 1 ≤ j → j < i → ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      (a : ℝ) ≤ exp (15 * s j / 4) ∧ (b : ℝ) ≤ exp (15 * s j / 4) ∧
      Z j = log a - log b)
    (he : ∀ j, 1 ≤ j → j < i →
      |Z (j + 1) - 3 * Z j + Z (j - 1)| ≤ 12 * exp (-17 * s j / 4)) :
    Z i ≠ 0 := by
  exact no_zero_of_separation (c := 12) Z s hi h₁ h₀
    (fun j hj hj' => errors_smaller (hs j hj hj')) hr he

end Brocard.Draft.UnitHeight.Exchange
