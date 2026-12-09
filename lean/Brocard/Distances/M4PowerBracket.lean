import Mathlib.Algebra.GroupWithZero.Nat
import Mathlib.Tactic.Linarith

/-!
Claim M4.24: an exact consecutive-power bracket and finite-degree inequality
for a difference of two positive powers of the same integer base.
These are the mathematical basis of the factorization-free enumerator.
-/

namespace Brocard.CommonBase

/-- A positive difference of same-base powers lies strictly between the two
consecutive top powers `(b-1)^(i+d)` and `b^(i+d)`. Its size also bounds the
top exponent, independently of any factorization. -/
theorem power_difference_bracket {b i d : ℕ} (hb : 2 ≤ b)
    (hi : 1 ≤ i) (hd : 1 ≤ d) :
    (b - 1) ^ (i + d) < b ^ (i + d) - b ^ i ∧
      b ^ (i + d) - b ^ i < b ^ (i + d) ∧
      2 ^ (i + d - 1) ≤ b ^ (i + d) - b ^ i := by
  let k := i + d - 1
  have hk : 1 ≤ k := by dsimp [k]; omega
  have hsum : i + d = k + 1 := by dsimp [k]; omega
  have hik : i ≤ k := by dsimp [k]; omega
  have hpowi : b ^ i ≤ b ^ k := Nat.pow_le_pow_right (by omega) hik
  have hpowpos : 0 < b ^ i := Nat.pow_pos (by omega)
  have hbase : b - 1 < b := by omega
  have hstep : (b - 1) ^ k < b ^ k := Nat.pow_lt_pow_left hbase (by omega)
  have hstepmul : (b - 1) ^ k * (b - 1) < b ^ k * (b - 1) :=
    Nat.mul_lt_mul_of_pos_right hstep (by omega)
  have htwo : 2 ^ k ≤ b ^ k := Nat.pow_le_pow_left hb k
  have hlarge : b ^ i ≤ b ^ k * b := by nlinarith
  have hsub : b ^ k * b - b ^ i + b ^ i = b ^ k * b := Nat.sub_add_cancel hlarge
  have hsubbase : b - 1 + 1 = b := by omega
  have hsplit := congrArg (fun x : ℕ => b ^ k * x) hsubbase
  simp only [Nat.mul_add, Nat.mul_one] at hsplit
  have hlower : b ^ k * (b - 1) ≤ b ^ k * b - b ^ i := by omega
  have hlowerB : b ^ k ≤ b ^ k * b - b ^ i := by
    have hmul := Nat.mul_le_mul_left (b ^ k) (show 1 ≤ b - 1 by omega)
    simp only [Nat.mul_one] at hmul
    exact hmul.trans hlower
  rw [hsum, pow_succ, pow_succ]
  constructor
  · exact hstepmul.trans_le hlower
  constructor
  · omega
  · simpa [k] using htwo.trans hlowerB

end Brocard.CommonBase
