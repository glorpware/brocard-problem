import Mathlib

/-!
Claim B8.126. Pairs at depths i and j multiply to the pair at
depth i + j + 1. The second coordinate stays invertible modulo V.
The quadratic error at depth k is V^k times (-U)^(k+1).

Uncompiled draft. Depth zero stands for the first power, so no
identity element for the product is required.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- Multiplication on the two integral coordinates. -/
def combine (U V : ℤ) (P Q : ℤ × ℤ) : ℤ × ℤ :=
  (V * P.1 * Q.1 + U * P.2 * Q.2, V * (P.1 * Q.2 + P.2 * Q.1) - P.2 * Q.2)

/-- Quadratic form whose vanishing characterizes a candidate slope. -/
def form (U V : ℤ) (P : ℤ × ℤ) : ℤ :=
  V * P.1 ^ 2 - P.1 * P.2 - U * P.2 ^ 2

/-- The integral representative, before modular reductions. -/
def liftPair (U V : ℤ) : ℕ → ℤ × ℤ
  | 0 => (0, 1)
  | k + 1 => combine U V (liftPair U V k) (0, 1)

private theorem combine_assoc (U V : ℤ) (P Q R : ℤ × ℤ) :
    combine U V (combine U V P Q) R = combine U V P (combine U V Q R) := by
  apply Prod.ext <;> simp only [combine] <;> ring

/-- Squaring the pair at depth i takes us to depth 2i+1. -/
theorem liftPair_add (U V : ℤ) (i j : ℕ) :
    liftPair U V (i + j + 1) = combine U V (liftPair U V i) (liftPair U V j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    change combine U V (liftPair U V (i + j + 1)) (0, 1) =
      combine U V (liftPair U V i) (combine U V (liftPair U V j) (0, 1))
    rw [ih, combine_assoc]

/-- Coprimality is unconditional, even when the numerator shares factors with V. -/
theorem liftPair_unit (U V : ℤ) (k : ℕ) : IsCoprime V (liftPair U V k).2 := by
  induction k with
  | zero => exact isCoprime_one_right
  | succ k ih =>
    obtain ⟨r, s, h⟩ := ih
    refine ⟨r + s * (liftPair U V k).1, -s, ?_⟩
    simp only [liftPair, combine]
    linarith only [h]

private theorem form_combine (U V : ℤ) (P Q : ℤ × ℤ) :
    form U V (combine U V P Q) = V * form U V P * form U V Q := by
  simp only [form, combine]
  ring

theorem liftPair_form (U V : ℤ) (k : ℕ) :
    form U V (liftPair U V k) = V ^ k * (-U) ^ (k + 1) := by
  induction k with
  | zero => simp [liftPair, form]
  | succ k ih =>
    have h₀ : form U V (0, 1) = -U := by simp [form]
    rw [liftPair, form_combine, ih, h₀, pow_succ V k, pow_succ (-U) (k + 1)]
    ring

end Brocard.Draft.Support
