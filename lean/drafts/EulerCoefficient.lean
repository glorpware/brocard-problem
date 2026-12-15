import Mathlib

/-!
Claim E3.140. If the trace at a good prime p has absolute
value at most p-1, the Euler recurrence bounds the coefficient
at p^j by p^j in absolute value.

Uncompiled draft. This does not supply the local models or
Euler factors. The argument works for any real p ≥ 1.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem euler_coefficient {p : ℝ} (hp : 1 ≤ p) (a : ℕ → ℝ)
    (h₀ : a 0 = 1) (h₁ : |a 1| ≤ p-1)
    (recurrence : ∀ j, a (j+2) = a 1 * a (j+1) - p * a j)
    (j : ℕ) : |a j| ≤ p^j := by
  have hpos : 0 ≤ p := le_trans zero_le_one hp
  induction j using Nat.twoStepInduction with
  | zero => simp [h₀]
  | one => rw [pow_one]; linarith
  | more j ih ih' =>
    rw [recurrence]
    calc
      _ ≤ |a 1 * a (j+1)| + |p * a j| := abs_sub _ _
      _ = |a 1| * |a (j+1)| + p * |a j| := by
        rw [abs_mul, abs_mul, abs_of_nonneg hpos]
      _ ≤ (p-1) * p^(j+1) + p * p^j :=
        add_le_add (mul_le_mul h₁ ih' (abs_nonneg _) (sub_nonneg.mpr hp))
          (mul_le_mul_of_nonneg_left ih hpos)
      _ = _ := by ring

end Brocard.Draft.Frey
