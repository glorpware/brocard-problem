-- --- Imports --- --

import drafts.ConditionalHeight.Local

/-!
Claim E8.11. Negation exchanges the two tests. The short and long flags give
at least the required gain on average, including the separate losses at 3
and at primes of exponent one.

Uncompiled draft of the common sign argument from §1 of the source comparison.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open Real

-- --- Negation --- --

----------------------------------------------------------------
/-- Use multiplication by -1. The additive error alone would lose positive depth. -/
theorem J.neg {p : ℕ} [Fact p.Prime] {x : PadicAlgCl p} {c d : ℝ}
    (hx : J x c d) (hd : d ≤ c) : J (-x) c d := by
  obtain ⟨hi, hc, hD⟩ := hx
  have hd' := hc.trans ((scale_strict p).antitone hd)
  refine ⟨by rwa [norm_neg], by rwa [norm_neg], fun j => ?_⟩
  rw [← neg_one_mul x]
  apply j.mul_bound (by simp) hi
  · simpa using hd'
  · exact (mul_le_of_le_one_right (norm_nonneg _)
      (j.sign_bound (ε := -1) (Or.inr rfl))).trans hd'
  · simpa using hD j

-- --- Flag scores --- --

----------------------------------------------------------------
/-- Rational lower slopes for the short and long flags. -/
def rate (short : Bool) : ℝ := if short then 2 / 3 else 4 / 15

----------------------------------------------------------------
/-- Logarithms of the two target norms for the hexagonal metric. -/
def flagLog (short : Bool) : ℝ := if short then log (4 / 3) / 4 else log 12 / 4

----------------------------------------------------------------
/-- The eighth power removes both the square root and the exponential. -/
private theorem eighth_power (x : ℝ) (hx : 0 < x) :
    (exp (-(log x / 4) / 2) * sqrt 3) ^ 8 = 81 / x := by
  have h₁ : exp (-(log x / 4) / 2) ^ 8 = x⁻¹ := by
    rw [← exp_nat_mul, show ((8 : ℕ) : ℝ) * (-(log x / 4) / 2) = -log x by push_cast; ring,
      exp_neg, exp_log hx]
  have h₂ : sqrt 3 ^ 8 = 81 := by
    rw [show (8 : ℕ) = 2 * 4 by decide, pow_mul, sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
    norm_num
  rw [mul_pow, h₁, h₂, div_eq_mul_inv, mul_comm]

----------------------------------------------------------------
/-- Compare the eighth powers with the rational target slopes shifted by one. -/
theorem rate_lt (short : Bool) : rate short < exp (-flagLog short / 2) * sqrt 3 - 1 := by
  have h : (rate short + 1) ^ 8 < (exp (-flagLog short / 2) * sqrt 3) ^ 8 := by
    cases short
    · change (4 / 15 + 1 : ℝ) ^ 8 < (exp (-(log 12 / 4) / 2) * sqrt 3) ^ 8
      rw [eighth_power 12 (by norm_num)]
      norm_num
    · change (2 / 3 + 1 : ℝ) ^ 8 < (exp (-(log (4 / 3) / 4) / 2) * sqrt 3) ^ 8
      rw [eighth_power (4 / 3) (by norm_num)]
      norm_num
  by_contra! he
  exact (not_le_of_gt h) (pow_le_pow_left₀ (by positivity) (by linarith) 8)

-- --- Opposite signs --- --

----------------------------------------------------------------
/-- Retain a common nonnegative depth for both signs in the active case. -/
def creditDepth (p e : ℕ) : ℝ :=
  (e : ℝ) / 2 - (if p = 3 then 5 / 2 else 1)

----------------------------------------------------------------
/-- Use the light bound at simple primes and the lower slope at higher powers. -/
def credit (p e : ℕ) (short : Bool) : ℝ :=
  if e = 1 then -1 / 2 else rate short * creditDepth p e

----------------------------------------------------------------
/-- In both orders, the sum of the two lower bounds is twice the requested gain. -/
theorem credit_pair {p e : ℕ} (he : e ≠ 0) (h₃ : p = 3 → 5 ≤ e) (b : Bool) :
    credit p e b + credit p e (!b) = 2 * gain p e := by
  by_cases hu : e = 1
  · subst e
    have hp : p ≠ 3 := fun h => by have := h₃ h; omega
    norm_num [credit, gain, weight, hp]
  cases b <;> simp [credit, creditDepth, rate, gain, weight, he, hu] <;>
    split_ifs <;> ring

end Brocard.Draft.ConditionalHeight
