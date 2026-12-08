import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

/-! Claim B3.5. Every composite modulus at most twice a sufficiently large
factorial index divides the factorial. -/

namespace Brocard

private theorem product_dvd_factorial_of_lt {a b n : ℕ}
    (ha : 0 < a) (hab : a < b) (hbn : b ≤ n) : a * b ∣ n.factorial := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show b ≠ 0 by omega)
  apply dvd_trans _ (Nat.factorial_dvd_factorial hbn)
  rw [Nat.factorial_succ, Nat.mul_comm a]
  exact Nat.mul_dvd_mul_left _ (Nat.dvd_factorial ha (by omega))

/-- For n ≥ 8, a composite modulus m with 2 ≤ m ≤ 2n divides n!. -/
theorem composite_dvd_factorial {n m : ℕ} (hn : 8 ≤ n)
    (hm : 2 ≤ m) (hbound : m ≤ 2 * n) (hc : ¬m.Prime) : m ∣ n.factorial := by
  obtain ⟨a, b, ham, hbm, rfl⟩ := (Nat.not_prime_iff_exists_mul_eq hm).mp hc
  have ha : 2 ≤ a := by
    by_contra! h
    interval_cases a <;> simp_all
  have hb : 2 ≤ b := by
    by_contra! h
    interval_cases b <;> simp_all
  have han : a ≤ n := by nlinarith [Nat.mul_le_mul_left a hb]
  have hbn : b ≤ n := by nlinarith [Nat.mul_le_mul_right b ha]
  rcases lt_trichotomy a b with hab | rfl | hba
  · exact product_dvd_factorial_of_lt (by omega) hab hbn
  · have htwice : 2 * a ≤ n := by
      by_cases hsmall : a < 4
      · omega
      · nlinarith [Nat.mul_le_mul_left a (show 4 ≤ a by omega)]
    exact dvd_trans (Nat.mul_dvd_mul_left a (dvd_mul_left a 2))
      (product_dvd_factorial_of_lt (by omega) (by omega) htwice)
  · rw [Nat.mul_comm]
    exact product_dvd_factorial_of_lt (by omega) hba han

end Brocard
