import Mathlib

/-!
Claim U1.22. Equal factorials modulo p² across two reflected even blocks
give a root of the compressed polynomial modulo p² at which the derivative
vanishes modulo p. Different starts below the midpoint give different
arguments modulo p.

Uncompiled draft. The derivative is evaluated by the product rule.
-/

set_option autoImplicit false

namespace Brocard.Draft.ReflectedGap

/-- Pair the factors equidistant from the center of the block. -/
def product : ℕ → ℤ → ℤ
  | 0, _ => 1
  | m + 1, t => product m t * (t - (m : ℤ) * (m + 1))

/-- The product must equal one at a collision. -/
def f (m : ℕ) (t : ℤ) : ℤ := product m t - 1

/-- Formal derivative evaluated at t. -/
def slope : ℕ → ℤ → ℤ
  | 0, _ => 0
  | m + 1, t => slope m t * (t - (m : ℤ) * (m + 1)) + product m t

/-- The argument of the compressed product for the interval (x, x + 2m]. -/
def arg (x m : ℕ) : ℤ := ((x : ℤ) + m) * (x + m + 1)

theorem center (m x : ℕ) :
    (((x + 1).ascFactorial (2 * m) : ℕ) : ℤ) = product m (arg x m) := by
  induction m generalizing x with
  | zero => simp [product]
  | succ m ih =>
    have hu : (x + 1).ascFactorial (2 * m + 1) =
        (x + 1) * (x + 1 + 1).ascFactorial (2 * m) := by
      rw [Nat.ascFactorial_succ]
      exact (Nat.succ_ascFactorial (x + 1) (2 * m)).symm
    rw [show 2 * (m + 1) = (2 * m + 1).succ by omega, Nat.ascFactorial_succ,
      hu, Nat.cast_mul, Nat.cast_mul, ih (x + 1), product]
    rw [show arg (x + 1) m = arg x (m + 1) by unfold arg; push_cast; ring]
    unfold arg
    push_cast
    ring

/-- The first-order Taylor remainder is a multiple of the square of the step. -/
theorem difference (m : ℕ) (t a : ℤ) :
    a ^ 2 ∣ product m (t + a) - product m t - a * slope m t := by
  induction m with
  | zero => simp [product, slope]
  | succ m ih =>
    obtain ⟨k, hk⟩ := ih
    refine ⟨k * (t + a - (m : ℤ) * (m + 1)) + slope m t, ?_⟩
    simp only [product, slope]
    linear_combination (t + a - (m : ℤ) * (m + 1)) * hk

theorem root {p x m : ℕ} (hp : p.Prime) (hx : x < p)
    (h : x.factorial ≡ (x + 2 * m).factorial [MOD p ^ 2]) :
    (p : ℤ) ^ 2 ∣ f m (arg x m) := by
  have he : x.factorial * 1 ≡ x.factorial * (x + 1).ascFactorial (2 * m) [MOD p ^ 2] := by
    rw [mul_one, Nat.factorial_mul_ascFactorial]
    exact h
  have hc := Nat.ModEq.cancel_left_of_coprime
    ((hp.coprime_factorial_of_lt hx).pow_left 2).gcd_eq_one he
  simpa only [f, Nat.cast_pow, Nat.cast_one, center] using Nat.modEq_iff_dvd.mp hc

private theorem unit_between {p : ℕ} {a : ℤ} (ha : 0 < a) (hb : a < p) :
    ¬ (p : ℤ) ∣ a := by
  intro hd
  exact ha.ne' (Int.eq_zero_of_abs_lt_dvd hd (by rwa [abs_of_pos ha]))

/-- Distinct starts of equal positive even length give distinct arguments. -/
theorem arg_separate {p x z m : ℕ} (hp : p.Prime) (hx : x < z) (hm : 0 < m)
    (hz : 2 * (z + 2 * m) < p) : ¬ (p : ℤ) ∣ arg z m - arg x m := by
  rw [show arg z m - arg x m =
      ((z : ℤ) - x) * ((z : ℤ) + x + 2 * m + 1) by unfold arg; ring]
  intro hd
  rcases (Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hd with ha | hb
  · exact unit_between (by omega) (by omega) ha
  · exact unit_between (by omega) (by omega) hb

/-- Two reflected factorial congruences force a stationary compressed root. -/
theorem stationary {p x z m : ℕ} (hp : p.Prime) (hx : x < z)
    (hs : x + z + 2 * m + 1 = p)
    (h₁ : x.factorial ≡ (x + 2 * m).factorial [MOD p ^ 2])
    (h₂ : z.factorial ≡ (z + 2 * m).factorial [MOD p ^ 2]) :
    (p : ℤ) ^ 2 ∣ f m (arg x m) ∧ (p : ℤ) ∣ slope m (arg x m) := by
  refine ⟨root hp (by omega) h₁, ?_⟩
  have hz : arg z m = arg x m + (p : ℤ) * ((z : ℤ) - x) := by
    rw [← hs]
    unfold arg
    push_cast
    ring
  obtain ⟨a, ha⟩ := root hp (by omega) h₁
  obtain ⟨b, hb⟩ := root hp (by omega) h₂
  unfold f at ha hb
  rw [hz] at hb
  obtain ⟨c, hc⟩ := difference m (arg x m) ((p : ℤ) * ((z : ℤ) - x))
  have hd : (p : ℤ) ∣ ((z : ℤ) - x) * slope m (arg x m) := by
    refine ⟨b - a - ((z : ℤ) - x) ^ 2 * c, ?_⟩
    apply mul_left_cancel₀ (show (p : ℤ) ≠ 0 by exact_mod_cast hp.ne_zero)
    linear_combination hb - ha - hc
  exact ((Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hd).resolve_left
    (unit_between (by omega) (by omega))

end Brocard.Draft.ReflectedGap
