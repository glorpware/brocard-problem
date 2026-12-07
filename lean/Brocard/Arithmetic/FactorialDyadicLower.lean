import Mathlib

/-!
Claim A8.33: if n >= 2^(t+3), then n! >= 2^(n(t+1)+3).
Draft, not built.
-/

namespace Brocard.OddCapacity

theorem factorial_dyadic_lower (t n : ℕ) (hn : 2 ^ (t + 3) ≤ n) :
    2 ^ (n * (t + 1) + 3) ≤ n.factorial := by
  have hbase (s : ℕ) : 2 ^ (2 ^ (s + 3) * (s + 1) + 3) ≤
      (2 ^ (s + 3) : ℕ).factorial := by
    induction s with
    | zero => norm_num [Nat.factorial]
    | succ s ih =>
      let m : ℕ := 2 ^ (s + 3)
      change 2 ^ (m * (s + 1) + 3) ≤ m.factorial at ih
      have hpow : (2 : ℕ) ^ (s + 1 + 3) = 2 * m := by
        rw [show s + 1 + 3 = s + 3 + 1 by omega, pow_succ]
        exact Nat.mul_comm _ _
      rw [hpow]
      have hstep := Nat.factorial_mul_pow_sub_le_factorial
        (n := m) (m := 2 * m) (by omega)
      have hstep' : m.factorial * m ^ m ≤ (2 * m).factorial := by
        simpa [show 2 * m - m = m by omega] using hstep
      calc
        _ = 2 ^ (m * (s + 1) + 3) * m ^ m := by
          dsimp [m]
          rw [← pow_mul, ← pow_add]
          congr 1 <;> ring
        _ ≤ m.factorial * m ^ m := Nat.mul_le_mul_right _ ih
        _ ≤ _ := hstep'
  let m : ℕ := 2 ^ (t + 3)
  change m ≤ n at hn
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hn
  have hb : 2 ^ (m * (t + 1) + 3) ≤ m.factorial := hbase t
  have hs : m.factorial * m ^ j ≤ (m + j).factorial := by
    simpa using Nat.factorial_mul_pow_sub_le_factorial
      (n := m) (m := m + j) (by omega)
  calc
    2 ^ ((m + j) * (t + 1) + 3) ≤ 2 ^ (m * (t + 1) + 3 + (t + 3) * j) := by
      apply Nat.pow_le_pow_right (by decide)
      nlinarith
    _ = 2 ^ (m * (t + 1) + 3) * m ^ j := by
      dsimp [m]; rw [pow_add, pow_mul]
    _ ≤ m.factorial * m ^ j := Nat.mul_le_mul_right _ hb
    _ ≤ _ := hs

end Brocard.OddCapacity
