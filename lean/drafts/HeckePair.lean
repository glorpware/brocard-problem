import Mathlib

/-!
Claim E3.60 (AD9). Above height 1/Q an element with |c| ≥ Q
moves a point below the strip. Each Hecke pair of coefficients at a
good prime contributes at least 3/4 before weighting.

Uncompiled draft. The last theorem gives the resulting finite weighted
sum bound. The transformation formula for imaginary parts and the
Fourier integral for the norm are separate from these inequalities.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset Real

theorem strip_separation {Q c x y d : ℝ} (hQ : 0 < Q) (hc : Q ≤ |c|)
    (hy : 1 / Q < y) : y / ((c * x + d) ^ 2 + (c * y) ^ 2) < 1 / Q := by
  have hp := (one_div_pos.mpr hQ).trans hy
  have h₁ := (div_lt_iff₀ hQ).mp hy
  have h₂ : Q ^ 2 ≤ c ^ 2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ hQ.le hc 2
  have h₃ : y * Q < (c * x + d) ^ 2 + (c * y) ^ 2 := by
    nlinarith only [mul_lt_mul_of_pos_left h₁ (mul_pos hp hQ),
      mul_le_mul_of_nonneg_right h₂ (sq_nonneg y), sq_nonneg (c * x + d)]
  have hden := (mul_pos hp hQ).trans h₃
  exact (div_lt_div_iff₀ hden hQ).mpr (by simpa only [one_mul] using h₃)

theorem hecke_pair {a b p : ℝ} (hp : 0 < p) (hrel : b = a ^ 2 - p) :
    3 / 4 ≤ a ^ 2 / p + b ^ 2 / p ^ 2 := by
  rw [hrel, show a ^ 2 / p + (a ^ 2 - p) ^ 2 / p ^ 2 =
    (a ^ 2 / p - 1 / 2) ^ 2 + 3 / 4 by field_simp; ring]
  exact le_add_of_nonneg_left (sq_nonneg _)

private theorem exp_weight {Q x : ℝ} (hQ : 0 < Q) (hx : x ≤ Q / (8 * π)) :
    exp (-(1 / 2)) ≤ exp (-4 * π * x / Q) := by
  apply exp_le_exp.mpr
  rw [le_div_iff₀ hQ]
  linarith only [(le_div_iff₀ (by positivity : 0 < 8 * π)).mp hx]

theorem hecke_weighted_sum (s : Finset ℕ) (a : ℕ → ℝ) {Q : ℝ} (hQ : 0 < Q)
    (hp : ∀ p ∈ s, p.Prime) (hs : ∀ p ∈ s, (p : ℝ) ^ 2 ≤ Q / (8 * π))
    (hrel : ∀ p ∈ s, a (p ^ 2) = a p ^ 2 - p) :
    (s.card : ℝ) * (3 / 4 * exp (-(1 / 2))) ≤
      ∑ p ∈ s, (a p ^ 2 / p * exp (-4 * π * p / Q) +
        a (p ^ 2) ^ 2 / (p : ℝ) ^ 2 * exp (-4 * π * (p : ℝ) ^ 2 / Q)) := by
  rw [show (s.card : ℝ) * (3 / 4 * exp (-(1 / 2))) =
    ∑ _p ∈ s, (3 / 4 * exp (-(1 / 2))) by simp]
  apply sum_le_sum
  intro p h
  have h₁ : 1 < (p : ℝ) := by exact_mod_cast (hp p h).one_lt
  have h₂ : 0 < (p : ℝ) := by linarith
  have h₃ : (p : ℝ) ≤ Q / (8 * π) := (show (p : ℝ) ≤ (p : ℝ) ^ 2 by
    nlinarith only [h₁]).trans (hs p h)
  refine (mul_le_mul_of_nonneg_right (hecke_pair h₂ (hrel p h)) (exp_pos _).le).trans ?_
  rw [add_mul]
  exact add_le_add (mul_le_mul_of_nonneg_left (exp_weight hQ h₃) (by positivity))
    (mul_le_mul_of_nonneg_left (exp_weight hQ (hs p h)) (by positivity))

end Brocard.Draft.Frey
