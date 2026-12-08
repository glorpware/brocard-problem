import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Algebra.Group.Nat.Defs

/-!
Claim E1.12. An explicit factorial threshold for the quantitative abc criterion.
A balanced product checks the initial inequality by kernel evaluation. At every
subsequent step the factorial multiplier exceeds the exponential multiplier 64.
-/

namespace Brocard

/-- Product of `length` integers starting at `start`, splitting the range at
its midpoint for the first `depth` levels. -/
def balancedAscendingProduct : (depth start length : Nat) → Nat
  | 0, a, k => a.ascFactorial k
  | d + 1, a, k =>
    let j := k / 2
    balancedAscendingProduct d a j * balancedAscendingProduct d (a + j) (k - j)

/-- Splitting a rising factorial into smaller intervals preserves its exact value. -/
theorem balancedAscendingProduct_eq (d a k : Nat) :
    balancedAscendingProduct d a k = a.ascFactorial k := by
  induction d generalizing a k with
  | zero => rfl
  | succ d ih =>
    simp only [balancedAscendingProduct, ih]
    rw [Nat.ascFactorial_mul_ascFactorial]
    congr 1
    omega

set_option maxRecDepth 1000 in
set_option maxHeartbeats 8000000 in
private theorem threshold_base :
    (4 * (10 ^ 137979) ^ 2 * 64 ^ 100001 : ℕ) < Nat.factorial 100001 := by
  rw [← Nat.one_ascFactorial, ← balancedAscendingProduct_eq 10]
  decide +kernel

private theorem growth {A : ℕ} (base : A * 64 ^ 100001 < Nat.factorial 100001)
    {n : ℕ} (hn : 100001 ≤ n) : A * 64 ^ n < n.factorial := by
  induction n, hn using Nat.le_induction with
  | base => exact base
  | succ n hn ih =>
    rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.factorial_succ]
    calc
      _ < n.factorial * 64 := Nat.mul_lt_mul_of_pos_right ih (by decide)
      _ ≤ (n + 1) * n.factorial := by
        rw [Nat.mul_comm n.factorial]
        exact Nat.mul_le_mul_right _ (by omega)

/-- The threshold inequality valid above the kernel-checked Brocard search. -/
theorem explicit_factorial_abc_threshold {n : ℕ} (hn : 100001 ≤ n) :
    4 * (10 ^ 137979) ^ 2 * 64 ^ n < n.factorial :=
  growth (A := 4 * (10 ^ 137979) ^ 2) threshold_base hn

/-- Past the search bound, each additional factorial factor absorbs a factor
of 39² in the squared constant, along with the next power of 64. -/
private theorem growth_step {C n : ℕ} (bound : 4 * C ^ 2 * 64 ^ n < n.factorial)
    (large : 64 * 39 ^ 2 ≤ n + 1) :
    4 * (C * 39) ^ 2 * 64 ^ (n + 1) < (n + 1).factorial := by
  calc
    _ = (4 * C ^ 2 * 64 ^ n) * (64 * 39 ^ 2) := by
      rw [Nat.mul_pow, Nat.pow_succ 64 n]
      ac_rfl
    _ < n.factorial * (64 * 39 ^ 2) := Nat.mul_lt_mul_of_pos_right bound (by decide)
    _ ≤ (n + 1).factorial := by
      rw [Nat.factorial_succ, Nat.mul_comm n.factorial]
      exact Nat.mul_le_mul_right _ large

private theorem shifted_growth (C : ℕ)
    (base : ∀ {n : ℕ}, 100001 ≤ n → 4 * C ^ 2 * 64 ^ n < n.factorial)
    (s : ℕ) {n : ℕ} (hn : 100001 + s ≤ n) :
    4 * (C * 39 ^ s) ^ 2 * 64 ^ n < n.factorial := by
  induction s generalizing n with
  | zero => simpa using base hn
  | succ s ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [Nat.pow_succ 39 s, ← Nat.mul_assoc]
      exact growth_step (ih (by omega)) (by omega)

/-- Increasing the index threshold by s allows a factor 39^s in the constant. -/
theorem explicit_factorial_abc_threshold_shift (s : ℕ) {n : ℕ} (hn : 100001 + s ≤ n) :
    4 * (10 ^ 137979 * 39 ^ s) ^ 2 * 64 ^ n < n.factorial :=
  shifted_growth (10 ^ 137979) (fun h => explicit_factorial_abc_threshold h) s hn

end Brocard
