import Mathlib
import Brocard.Arithmetic.LargeExponentBudget
import Brocard.Arithmetic.ExactValuationInterval
import Brocard.Arithmetic.FactorialDigitBracket

/-!
Claim A8.25: for n >= 24 and n <= 2^L, a normalized odd-prime-power
neighbor of exponent q > 2L forces divisibility by q at 2, 3, 5 and
the valuation ratios 4:2:1. Draft, not built or axiom-audited.
-/

namespace Brocard.LargeExponent

theorem large_exponent_dichotomy {n N u v q L : ℕ} (hn : 24 ≤ n)
    (hnL : n ≤ 2 ^ L) (hq : q.Prime) (ho : Odd q) (hqL : 2 * L < q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hF : n.factorial = 4 * N)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q) :
    q ∣ N.factorization 2 ∧ q ∣ N.factorization 3 ∧ q ∣ N.factorization 5 ∧
      N.factorization 2 = 2 * N.factorization 3 ∧
      N.factorization 2 = 4 * N.factorization 5 := by
  have hL : 5 ≤ L := by
    by_contra! h
    interval_cases L <;> norm_num at hnL <;> omega
  have hNp : 0 < N := by
    rw [hN]
    exact Nat.mul_pos (pow_pos (by omega : 0 < u) _) hv
  have hfac (p : ℕ) : n.factorial.factorization p = (4 : ℕ).factorization p + N.factorization p := by
    rw [hF, Nat.factorization_mul (by decide : (4 : ℕ) ≠ 0) hNp.ne', Finsupp.add_apply]
  have h42 : (4 : ℕ).factorization 2 = 2 := by
    change (2 ^ 2 : ℕ).factorization 2 = 2
    exact Nat.factorization_pow_self Nat.prime_two
  have h43 : (4 : ℕ).factorization 3 = 0 :=
    Nat.factorization_eq_zero_of_not_dvd (by decide)
  have h45 : (4 : ℕ).factorization 5 = 0 :=
    Nat.factorization_eq_zero_of_not_dvd (by decide)
  have he2 := hfac 2
  have he3 := hfac 3
  have he5 := hfac 5
  rw [h42] at he2
  rw [h43, zero_add] at he3
  rw [h45, zero_add] at he5
  have hi2 := (Brocard.Distribution.exact_valuation_interval
    (n := n) (p := 2) Nat.prime_two rfl).1
  have hi3 := (Brocard.Distribution.exact_valuation_interval
    (n := n) (p := 3) (by decide) rfl).1
  have hi5 := (Brocard.Distribution.exact_valuation_interval
    (n := n) (p := 5) (by decide) rfl).1
  have force (p b : ℕ) (hp : p.Prime) (hpq : p < q) (hb : 2 ^ b ≤ p)
      (hmass : n + 4 ≤ 4 * (b * N.factorization p)) : q ∣ N.factorization p := by
    rcases large_exponent_budget hp hq ho hpq hu hv hN hF hadj hnL hb with hd | hs
    · exact hd
    · exfalso
      have h1 := Nat.mul_le_mul_right q hmass
      have h2 := Nat.mul_le_mul_left 2 hs
      have h3 := Nat.mul_lt_mul_of_pos_right hqL (by omega : 0 < n)
      nlinarith only [h1, h2, h3]
  have hd2 : q ∣ N.factorization 2 :=
    force 2 1 (by decide) (by omega) (by decide) (by omega)
  have hd3 : q ∣ N.factorization 3 :=
    force 3 1 (by decide) (by omega) (by decide) (by omega)
  have hd5 : q ∣ N.factorization 5 :=
    force 5 2 (by decide) (by omega) (by decide) (by omega)
  have h2pow : n < 2 ^ (L + 1) := by
    rw [pow_succ]
    have hpos : 0 < (2 : ℕ) ^ L := pow_pos (by decide) _
    omega
  have h3pow : n < 3 ^ L :=
    hnL.trans_lt (Nat.pow_lt_pow_left (by decide : (2 : ℕ) < 3) (by omega))
  have h5pow : n < 5 ^ ((L + 1) / 2) := calc
    _ ≤ 2 ^ L := hnL
    _ ≤ 2 ^ (2 * ((L + 1) / 2)) := Nat.pow_le_pow_right (by decide) (by omega)
    _ = 4 ^ ((L + 1) / 2) := by rw [pow_mul]; norm_num
    _ < _ := Nat.pow_lt_pow_left (by decide : (4 : ℕ) < 5) (by omega)
  have hB2 := Brocard.Distribution.factorial_digit_bracket Nat.prime_two h2pow
  have hB3 := Brocard.Distribution.factorial_digit_bracket (by decide : Nat.Prime 3) h3pow
  have hB5 := Brocard.Distribution.factorial_digit_bracket (by decide : Nat.Prime 5) h5pow
  rw [he2] at hB2
  rw [he3] at hB3
  rw [he5] at hB5
  norm_num at hB2 hB3 hB5
  have close {a b : ℕ} (ha : q ∣ a) (hb : q ∣ b)
      (hab : a ≤ b + 2 * L) (hba : b ≤ a + 2 * L) : a = b := by
    by_contra hh
    rcases lt_or_gt_of_ne hh with h | h
    · have hd : q ∣ b - a := Nat.dvd_sub hb ha
      have hle := Nat.le_of_dvd (by omega : 0 < b - a) hd
      omega
    · have hd : q ∣ a - b := Nat.dvd_sub ha hb
      have hle := Nat.le_of_dvd (by omega : 0 < a - b) hd
      omega
  exact ⟨hd2, hd3, hd5,
    close hd2 (dvd_mul_of_dvd_right hd3 2) (by omega) (by omega),
    close hd2 (dvd_mul_of_dvd_right hd5 4) (by omega) (by omega)⟩

end Brocard.LargeExponent
