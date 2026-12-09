import Mathlib.Data.Nat.Choose.Factorization

/-!
Claim A11.1: for a prime p with T < p², the parity of v_p((T/2^i)!) is the i-th binary digit
of the quotient T/p.
-/

namespace Brocard.Dyadic

/-- With p² above the factorial index only the first term of Legendre's sum remains. -/
theorem first_legendre_digit {p n : ℕ} (hp : p.Prime) (hb : n < p^2) :
    n.factorial.factorization p = n/p := by
  by_cases hz : n=0
  · simp [hz]
  have h := Nat.factorization_factorial hp (Nat.log_lt_of_lt_pow hz hb)
  have hi : Finset.Ico (1:ℕ) 2 = {1} := by decide
  simpa [hi] using h

/-- A prime determines the whole valuation pattern via the quotients
of the largest index. Division by a power of two reads its binary digits. -/
theorem dyadic_digit {p T i : ℕ} (hp : p.Prime) (hb : T < p^2) :
    ((T / 2^i).factorial.factorization p) % 2 = ((T / p) / 2^i) % 2 := by
  rw [first_legendre_digit hp (lt_of_le_of_lt (Nat.div_le_self _ _) hb)]
  rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm]

/-- Every prime in the quotient cell has the prescribed valuation at all scales. -/
theorem digits_in_cell {p T j : ℕ} (hp : p.Prime) (hb : T < p^2)
    (hl : j*p ≤ T) (hu : T < (j+1)*p) (i : ℕ) :
    ((T/2^i).factorial.factorization p)%2 = (j/2^i)%2 := by
  have hj : T/p = j := Nat.div_eq_of_lt_le (by simpa [Nat.mul_comm] using hl) (by simpa [Nat.mul_comm] using hu)
  rw [dyadic_digit hp hb,hj]

end Brocard.Dyadic
